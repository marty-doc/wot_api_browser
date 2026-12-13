# gui.veh_post_progression.helpers runtime API

- Module: gui.veh_post_progression.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:56Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTION_TYPES", 
    "AccountSettings", 
    "ExtendedMoney", 
    "GROUP_ID_BY_LAYOUT", 
    "LayoutIterator", 
    "TankSetupLayouts", 
    "VPP_ENTRY_POINT_LAST_SEEN_STEP", 
    "VehicleState", 
    "_LAYOUT_TO_INSTALLED", 
    "chain", 
    "getInstalledShells", 
    "getVehicleState", 
    "needToShowCounter", 
    "parseActionCompDescr", 
    "setDisabledSwitches", 
    "setFeatures", 
    "storeLastSeenStep", 
    "typing", 
    "updateInvInstalled"
  ]
}

### gui.veh_post_progression.helpers.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.veh_post_progression.helpers.AccountSettings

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

### gui.veh_post_progression.helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

### gui.veh_post_progression.helpers.ExtendedMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### gui.veh_post_progression.helpers.ExtendedMoney.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.ExtendedMoney"
}

### gui.veh_post_progression.helpers.ExtendedMoney.isXPCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.ExtendedMoney"
}

### gui.veh_post_progression.helpers.ExtendedMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.ExtendedMoney"
}

### gui.veh_post_progression.helpers.ExtendedMoney.vehXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.ExtendedMoney"
}

### gui.veh_post_progression.helpers.ExtendedMoney.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.ExtendedMoney"
}

### gui.veh_post_progression.helpers.LayoutIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.helpers.LayoutIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.LayoutIterator"
}

### gui.veh_post_progression.helpers.TankSetupLayouts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.helpers.VPP_ENTRY_POINT_LAST_SEEN_STEP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.veh_post_progression.helpers.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.disabledSwitches

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.getDefaultState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.removeDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.VehicleState.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

### gui.veh_post_progression.helpers.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.helpers.getInstalledShells

- Kind: function
- Signature: (shellsCDs, shellsLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.helpers.getVehicleState

- Kind: function
- Signature: (actionCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.helpers.needToShowCounter

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.helpers.parseActionCompDescr

- Kind: function
- Signature: (compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.helpers.setDisabledSwitches

- Kind: function
- Signature: (state, groupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.helpers.setFeatures

- Kind: function
- Signature: (state, actionCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.helpers.storeLastSeenStep

- Kind: function
- Signature: (vehicleIntCD, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.helpers.updateInvInstalled

- Kind: function
- Signature: (invData, setupsIndexes)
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

- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.convert (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — DECLARES_METHOD → gui.veh_post_progression.helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.helpers.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.helpers.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.helpers.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.helpers.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.helpers.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.helpers.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.helpers.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.helpers.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.helpers.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.helpers.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.helpers.ExtendedMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.helpers.LayoutIterator — DECLARES_METHOD → gui.veh_post_progression.helpers.LayoutIterator.next (Runtime class dictionary)
- gui.veh_post_progression.helpers.LayoutIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.helpers.TankSetupLayouts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.addFeature (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.addUnlock (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.clean (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.getPair (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.hasFeature (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.isEmpty (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.isUnlocked (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.removeFeature (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.removePair (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.removeUnlock (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.setPair (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.toActionCDs (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.toRawData (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_METHOD → gui.veh_post_progression.helpers.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_PROPERTY → gui.veh_post_progression.helpers.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_PROPERTY → gui.veh_post_progression.helpers.VehicleState.features (Runtime property descriptor)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_PROPERTY → gui.veh_post_progression.helpers.VehicleState.pairs (Runtime property descriptor)
- gui.veh_post_progression.helpers.VehicleState — DECLARES_PROPERTY → gui.veh_post_progression.helpers.VehicleState.unlocks (Runtime property descriptor)
- gui.veh_post_progression.helpers.VehicleState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.helpers.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:56Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 96 relationships.
