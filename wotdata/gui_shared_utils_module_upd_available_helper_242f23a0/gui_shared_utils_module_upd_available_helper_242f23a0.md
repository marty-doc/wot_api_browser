# gui.shared.utils.module_upd_available_helper runtime API

- Module: gui.shared.utils.module_upd_available_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:42Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### gui.shared.utils.module_upd_available_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AccountSettings", 
    "BATTLE_MODE_VEHICLE_TAGS", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "_UnlockStats", 
    "_VehicleResearchInfo", 
    "_getNewCost", 
    "_getUnlockStats", 
    "_getVehicleResearchInfo", 
    "_isValidAccountType", 
    "_marksAsViewedAndSave", 
    "_validateAndGetVehicle", 
    "_validateVehicle", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getResearchInfo", 
    "getTypeOfCD", 
    "getVehicleResearchInfo", 
    "isOutOfWallet", 
    "namedtuple", 
    "typing", 
    "updateViewedItems"
  ]
}

### gui.shared.utils.module_upd_available_helper.AccountSettings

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

### gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.AccountSettings"
}

### gui.shared.utils.module_upd_available_helper.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.utils.module_upd_available_helper.IItemsCache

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

### gui.shared.utils.module_upd_available_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

### gui.shared.utils.module_upd_available_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

### gui.shared.utils.module_upd_available_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

### gui.shared.utils.module_upd_available_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

### gui.shared.utils.module_upd_available_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

### gui.shared.utils.module_upd_available_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

### gui.shared.utils.module_upd_available_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.module_upd_available_helper.IItemsCache"
}

### gui.shared.utils.module_upd_available_helper._UnlockStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehXP", 
    "isSeqUnlocked", 
    "isUnlocked"
  ], 
  "bases": [
    "gui.shared.utils.module_upd_available_helper.UnlockStats"
  ]
}

### gui.shared.utils.module_upd_available_helper._UnlockStats.getVehXP

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper._UnlockStats"
}

### gui.shared.utils.module_upd_available_helper._UnlockStats.isSeqUnlocked

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper._UnlockStats"
}

### gui.shared.utils.module_upd_available_helper._UnlockStats.isUnlocked

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper._UnlockStats"
}

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getNewViewedItems", 
    "getUnviewedItems", 
    "hasNewViewed", 
    "hasUnviewedItems", 
    "hasUnviewedVehicles", 
    "updateViewed"
  ], 
  "bases": [
    "gui.shared.utils.module_upd_available_helper.VehicleResearchInfo"
  ]
}

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.getNewViewedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.getUnviewedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasNewViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasUnviewedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasUnviewedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

### gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.updateViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.module_upd_available_helper._VehicleResearchInfo"
}

### gui.shared.utils.module_upd_available_helper._getNewCost

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper._getUnlockStats

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper._getVehicleResearchInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper._isValidAccountType

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper._marksAsViewedAndSave

- Kind: function
- Signature: (vehicle, researchInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper._validateAndGetVehicle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper._validateVehicle

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper.g_currentVehicle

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

### gui.shared.utils.module_upd_available_helper.getResearchInfo

- Kind: function
- Signature: (vehIntCD=, vehicle=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper.getTypeOfCD

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper.getVehicleResearchInfo

- Kind: function
- Signature: (vehIntCD=, vehicle=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper.isOutOfWallet

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.module_upd_available_helper.updateViewedItems

- Kind: function
- Signature: (vehIntCD=, vehicle=)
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

- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.convert (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.module_upd_available_helper.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.module_upd_available_helper.IItemsCache — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.IItemsCache — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.IItemsCache — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.IItemsCache — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.module_upd_available_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.module_upd_available_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.module_upd_available_helper.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.module_upd_available_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.module_upd_available_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.module_upd_available_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.module_upd_available_helper._UnlockStats — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper._UnlockStats.getVehXP (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._UnlockStats — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper._UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._UnlockStats — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper._UnlockStats.isUnlocked (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._UnlockStats — INHERITS → gui.shared.utils.module_upd_available_helper.UnlockStats (Runtime class __bases__)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.getNewViewedItems (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.getUnviewedItems (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasNewViewed (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasUnviewedItems (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.hasUnviewedVehicles (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo — DECLARES_METHOD → gui.shared.utils.module_upd_available_helper._VehicleResearchInfo.updateViewed (Runtime class dictionary)
- gui.shared.utils.module_upd_available_helper._VehicleResearchInfo — INHERITS → gui.shared.utils.module_upd_available_helper.VehicleResearchInfo (Runtime class __bases__)
- gui.shared.utils.module_upd_available_helper — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.shared.utils.module_upd_available_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.module_upd_available_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:42Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 79 relationships.
