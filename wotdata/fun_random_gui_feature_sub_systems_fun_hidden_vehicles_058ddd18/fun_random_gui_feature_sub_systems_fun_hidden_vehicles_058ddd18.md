# fun_random.gui.feature.sub_systems.fun_hidden_vehicles runtime API

- Module: fun_random.gui.feature.sub_systems.fun_hidden_vehicles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:54Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "CURRENT_VEHICLE", 
    "EVENT_BUS_SCOPE", 
    "FunHiddenVehicles", 
    "IFunRandomController", 
    "IItemsCache", 
    "IPrbListener", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "events", 
    "first", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getVehicleComparisonKey", 
    "isOnlyFunRandomVehicle", 
    "typing", 
    "viewvalues"
  ]
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings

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

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.CURRENT_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.EVENT_BUS_SCOPE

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

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunHiddenVehicles__itemsCache", 
    "_FunHiddenVehicles__onSelectVehicleInHangar", 
    "fini", 
    "startVehiclesListening", 
    "stopVehiclesListening", 
    "updateCurrentVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunHiddenVehicles", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles._FunHiddenVehicles__onSelectVehicleInHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.startVehiclesListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.stopVehiclesListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.updateCurrentVehicle

- Kind: method
- Signature: (self, desiredSubMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController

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

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache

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

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.getVehicleComparisonKey

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.isOnlyFunRandomVehicle

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.viewvalues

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

- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles._FunHiddenVehicles__onSelectVehicleInHangar (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.startVehiclesListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.stopVehiclesListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.updateCurrentVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles — INHERITS → skeletons.gui.game_control.IFunHiddenVehicles (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.startPrbListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.stopPrbListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.prbDispatcher (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.prbEntity (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles — IMPORTS → gui.shared.events (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:07Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 98 relationships.
