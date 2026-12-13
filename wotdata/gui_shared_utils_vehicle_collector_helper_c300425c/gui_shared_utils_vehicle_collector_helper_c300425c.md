# gui.shared.utils.vehicle_collector_helper runtime API

- Module: gui.shared.utils.vehicle_collector_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:49Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### gui.shared.utils.vehicle_collector_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL_NATIONS_INDEX", 
    "AccountSettings", 
    "IItemsCache", 
    "MIN_VEHICLE_LEVEL", 
    "MODULES_ANIMATION_SHOWN", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "getCollectibleVehicles", 
    "getCollectibleVehiclesInInventory", 
    "hasCollectibleVehicles", 
    "isAllCollectionPurchased", 
    "isAvailableForPurchase", 
    "lru_cache", 
    "replace_none_kwargs", 
    "typing", 
    "wasModulesAnimationShown"
  ]
}

### gui.shared.utils.vehicle_collector_helper.ALL_NATIONS_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings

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

### gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

### gui.shared.utils.vehicle_collector_helper.IItemsCache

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

### gui.shared.utils.vehicle_collector_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

### gui.shared.utils.vehicle_collector_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

### gui.shared.utils.vehicle_collector_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

### gui.shared.utils.vehicle_collector_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

### gui.shared.utils.vehicle_collector_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

### gui.shared.utils.vehicle_collector_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

### gui.shared.utils.vehicle_collector_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

### gui.shared.utils.vehicle_collector_helper.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.vehicle_collector_helper.MODULES_ANIMATION_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA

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

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

### gui.shared.utils.vehicle_collector_helper.getCollectibleVehicles

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.vehicle_collector_helper.getCollectibleVehiclesInInventory

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.vehicle_collector_helper.hasCollectibleVehicles

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.vehicle_collector_helper.isAllCollectionPurchased

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.vehicle_collector_helper.isAvailableForPurchase

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.vehicle_collector_helper.lru_cache

- Kind: function
- Signature: (maxsize=100, typed=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.vehicle_collector_helper.replace_none_kwargs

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

### gui.shared.utils.vehicle_collector_helper.wasModulesAnimationShown

- Kind: function
- Signature: ()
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

- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.convert (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.vehicle_collector_helper.IItemsCache — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.IItemsCache — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.IItemsCache — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.IItemsCache — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.vehicle_collector_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.vehicle_collector_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.vehicle_collector_helper.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.vehicle_collector_helper.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.vehicle_collector_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.vehicle_collector_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.vehicle_collector_helper.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.vehicle_collector_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:49Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 74 relationships.
