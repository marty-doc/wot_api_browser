# gui.collection.account_settings runtime API

- Module: gui.collection.account_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:53Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### gui.collection.account_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "AccountSettings", 
    "COLLECTIONS_INTRO_SHOWN", 
    "COLLECTIONS_NOTIFICATIONS", 
    "COLLECTIONS_SECTION", 
    "COLLECTIONS_TAB_SHOWN_IDS", 
    "COLLECTIONS_TAB_SHOWN_NEW_ITEMS", 
    "COLLECTIONS_UPDATED_ENTRY_SEEN", 
    "COLLECTION_RENEW_SEEN", 
    "COLLECTION_SHOWN_NEW_ITEMS", 
    "COLLECTION_SHOWN_NEW_ITEMS_COUNT", 
    "COLLECTION_SHOWN_NEW_REWARDS", 
    "COLLECTION_START_SEEN", 
    "COLLECTION_TUTORIAL_COMPLETED", 
    "EVENT_BUS_SCOPE", 
    "ICollectionsSystemController", 
    "LAST_SHOWN_COLLECTION_BALANCE", 
    "LAST_SHOWN_NEW_COLLECTION", 
    "SHOWN_COMPLETED_COLLECTIONS", 
    "addIntoCollectionsSection", 
    "events", 
    "existsInCollectionsSection", 
    "g_eventBus", 
    "getCollectionsSettings", 
    "getCollectionsTabCounter", 
    "getLastShownCollectionBalance", 
    "getShownNewItemsCount", 
    "isCollectionRenewSeen", 
    "isCollectionStartedSeen", 
    "isCollectionsUpdatedEntrySeen", 
    "isCompletedCollectionShown", 
    "isIntroShown", 
    "isItemNew", 
    "isNewCollection", 
    "isRewardNew", 
    "isTutorialCompleted", 
    "replace_none_kwargs", 
    "resetCollectionsTabCounter", 
    "setCollectionRenewSeen", 
    "setCollectionSettings", 
    "setCollectionStartedSeen", 
    "setCollectionTutorialCompleted", 
    "setCollectionsUpdatedEntrySeen", 
    "setIntroShown", 
    "setItemShown", 
    "setLastShownCollectionBalance", 
    "setLastShownNewCollection", 
    "setRewardShown", 
    "setShownCompletedCollection", 
    "setShownNewItemsCount"
  ]
}

### gui.collection.account_settings.AccountSettings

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

### gui.collection.account_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.AccountSettings"
}

### gui.collection.account_settings.COLLECTIONS_INTRO_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTIONS_NOTIFICATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTIONS_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTIONS_TAB_SHOWN_IDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTIONS_TAB_SHOWN_NEW_ITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTIONS_UPDATED_ENTRY_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTION_RENEW_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTION_SHOWN_NEW_ITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTION_SHOWN_NEW_ITEMS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTION_SHOWN_NEW_REWARDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTION_START_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.COLLECTION_TUTORIAL_COMPLETED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.EVENT_BUS_SCOPE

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

### gui.collection.account_settings.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.collection.account_settings.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.account_settings.ICollectionsSystemController"
}

### gui.collection.account_settings.LAST_SHOWN_COLLECTION_BALANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.LAST_SHOWN_NEW_COLLECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.SHOWN_COMPLETED_COLLECTIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.account_settings.addIntoCollectionsSection

- Kind: function
- Signature: (settingName, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.existsInCollectionsSection

- Kind: function
- Signature: (settingName, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.getCollectionsSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.getCollectionsTabCounter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.getLastShownCollectionBalance

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.getShownNewItemsCount

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.isCollectionRenewSeen

- Kind: function
- Signature: (collectionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.isCollectionStartedSeen

- Kind: function
- Signature: (collectionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.isCollectionsUpdatedEntrySeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.isCompletedCollectionShown

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.isIntroShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.isItemNew

- Kind: function
- Signature: (collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.isNewCollection

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.isRewardNew

- Kind: function
- Signature: (collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.isTutorialCompleted

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.collection.account_settings.resetCollectionsTabCounter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setCollectionRenewSeen

- Kind: function
- Signature: (collectionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setCollectionSettings

- Kind: function
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setCollectionStartedSeen

- Kind: function
- Signature: (collectionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setCollectionTutorialCompleted

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setCollectionsUpdatedEntrySeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setIntroShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setItemShown

- Kind: function
- Signature: (collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setLastShownCollectionBalance

- Kind: function
- Signature: (collectionId, itemCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setLastShownNewCollection

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setRewardShown

- Kind: function
- Signature: (collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setShownCompletedCollection

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.account_settings.setShownNewItemsCount

- Kind: function
- Signature: (collectionId, itemCount)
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

- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings._getValue (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings._readSection (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings._readUserSection (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings._setValue (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.clearCache (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.convert (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getCounters (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getFavorites (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getFilter (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getManualData (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getNotifications (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.rebindKey (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setCounters (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setFavorites (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setFilter (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setManualData (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setNotifications (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setSettings (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — DECLARES_METHOD → gui.collection.account_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.collection.account_settings.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.account_settings.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_METHOD → gui.collection.account_settings.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.collection.account_settings.ICollectionsSystemController — DECLARES_PROPERTY → gui.collection.account_settings.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.collection.account_settings.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.collection.account_settings.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.account_settings — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:53Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 78 relationships.
