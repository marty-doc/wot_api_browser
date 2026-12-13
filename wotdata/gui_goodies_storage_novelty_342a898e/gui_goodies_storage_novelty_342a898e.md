# gui.goodies.storage_novelty runtime API

- Module: gui.goodies.storage_novelty
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:46:58Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### gui.goodies.storage_novelty

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AccountSettings", 
    "DEMOUNT_KIT_SEEN", 
    "Event", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IStorageNovelty", 
    "RECERTIFICATION_FORM_SEEN", 
    "REQ_CRITERIA", 
    "StorageNovelty", 
    "SwitchState", 
    "dependency", 
    "g_clientUpdateManager"
  ]
}

### gui.goodies.storage_novelty.AccountSettings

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

### gui.goodies.storage_novelty.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

### gui.goodies.storage_novelty.DEMOUNT_KIT_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.goodies.storage_novelty.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.goodies.storage_novelty.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

### gui.goodies.storage_novelty.IItemsCache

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

### gui.goodies.storage_novelty.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

### gui.goodies.storage_novelty.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

### gui.goodies.storage_novelty.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

### gui.goodies.storage_novelty.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

### gui.goodies.storage_novelty.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

### gui.goodies.storage_novelty.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

### gui.goodies.storage_novelty.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

### gui.goodies.storage_novelty.ILobbyContext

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

### gui.goodies.storage_novelty.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

### gui.goodies.storage_novelty.IStorageNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.goodies.storage_novelty.RECERTIFICATION_FORM_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.goodies.storage_novelty.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.storage_novelty.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

### gui.goodies.storage_novelty.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

### gui.goodies.storage_novelty.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

### gui.goodies.storage_novelty.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

### gui.goodies.storage_novelty.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

### gui.goodies.storage_novelty.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

### gui.goodies.storage_novelty.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

### gui.goodies.storage_novelty.StorageNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_StorageNovelty__goodiesCache", 
    "_StorageNovelty__isRecertificationFormsEnabled", 
    "_StorageNovelty__itemsCache", 
    "_StorageNovelty__lobbyContext", 
    "_StorageNovelty__noveltyData", 
    "_StorageNovelty__onCacheResync", 
    "_StorageNovelty__onGoodiesUpdated", 
    "_StorageNovelty__resolveNovelty", 
    "fini", 
    "getItemsStatus", 
    "init", 
    "isItemsEnabled", 
    "noveltyCount", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "skeletons.gui.storage_novelty.IStorageNovelty"
  ]
}

### gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__isRecertificationFormsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__noveltyData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__onCacheResync

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__onGoodiesUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__resolveNovelty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty.getItemsStatus

- Kind: method
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty.isItemsEnabled

- Kind: method
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty.noveltyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty.setAsSeen

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.StorageNovelty.showNovelty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

### gui.goodies.storage_novelty.SwitchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.goodies.storage_novelty.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings._getValue (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings._readSection (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings._readUserSection (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings._setValue (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.clearCache (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.convert (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getCounters (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getFavorites (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getFilter (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getManualData (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getNotifications (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.rebindKey (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setCounters (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setFavorites (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setFilter (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setManualData (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setNotifications (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — DECLARES_METHOD → gui.goodies.storage_novelty.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.clear (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.fini (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — DECLARES_METHOD → gui.goodies.storage_novelty.IGoodiesCache.init (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.goodies.storage_novelty.IItemsCache — DECLARES_METHOD → gui.goodies.storage_novelty.IItemsCache.fini (Runtime class dictionary)
- gui.goodies.storage_novelty.IItemsCache — DECLARES_METHOD → gui.goodies.storage_novelty.IItemsCache.init (Runtime class dictionary)
- gui.goodies.storage_novelty.IItemsCache — DECLARES_METHOD → gui.goodies.storage_novelty.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.goodies.storage_novelty.IItemsCache — DECLARES_METHOD → gui.goodies.storage_novelty.IItemsCache.update (Runtime class dictionary)
- gui.goodies.storage_novelty.IItemsCache — DECLARES_PROPERTY → gui.goodies.storage_novelty.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.goodies.storage_novelty.IItemsCache — DECLARES_PROPERTY → gui.goodies.storage_novelty.IItemsCache.items (Runtime property descriptor)
- gui.goodies.storage_novelty.IItemsCache — DECLARES_PROPERTY → gui.goodies.storage_novelty.IItemsCache.waitForSync (Runtime property descriptor)
- gui.goodies.storage_novelty.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.clear (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.update (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_METHOD → gui.goodies.storage_novelty.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_PROPERTY → gui.goodies.storage_novelty.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.goodies.storage_novelty.ILobbyContext — DECLARES_PROPERTY → gui.goodies.storage_novelty.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.goodies.storage_novelty.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.storage_novelty.IStorageNovelty — INHERITS → skeletons.gui.INovelty (Runtime class __bases__)
- gui.goodies.storage_novelty.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.storage_novelty.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.storage_novelty.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.storage_novelty.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.storage_novelty.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.storage_novelty.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.storage_novelty.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.storage_novelty.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_METHOD → gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__isRecertificationFormsEnabled (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_METHOD → gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__onCacheResync (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_METHOD → gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__onGoodiesUpdated (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_METHOD → gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__resolveNovelty (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_METHOD → gui.goodies.storage_novelty.StorageNovelty.fini (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_METHOD → gui.goodies.storage_novelty.StorageNovelty.getItemsStatus (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_METHOD → gui.goodies.storage_novelty.StorageNovelty.init (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_METHOD → gui.goodies.storage_novelty.StorageNovelty.isItemsEnabled (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_METHOD → gui.goodies.storage_novelty.StorageNovelty.setAsSeen (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_PROPERTY → gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__noveltyData (Runtime property descriptor)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_PROPERTY → gui.goodies.storage_novelty.StorageNovelty.noveltyCount (Runtime property descriptor)
- gui.goodies.storage_novelty.StorageNovelty — DECLARES_PROPERTY → gui.goodies.storage_novelty.StorageNovelty.showNovelty (Runtime property descriptor)
- gui.goodies.storage_novelty.StorageNovelty — INHERITS → skeletons.gui.storage_novelty.IStorageNovelty (Runtime class __bases__)
- gui.goodies.storage_novelty.SwitchState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.goodies.storage_novelty — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.goodies.storage_novelty — IMPORTS → Event (Runtime module namespace reference)
- gui.goodies.storage_novelty — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:58Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 139 relationships.
