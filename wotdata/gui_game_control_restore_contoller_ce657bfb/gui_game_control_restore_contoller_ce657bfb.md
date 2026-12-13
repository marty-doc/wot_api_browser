# gui.game_control.restore_contoller runtime API

- Module: gui.game_control.restore_contoller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:53Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### gui.game_control.restore_contoller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "DEFAULT_MAX_TANKMEN_BUFFER_LENGTH", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IRestoreController", 
    "IntCDProtectionRequestCriteria", 
    "LAST_RESTORE_NOTIFICATION", 
    "MONEY_UNDEFINED", 
    "Notifiable", 
    "PeriodicNotifier", 
    "RestoreController", 
    "SystemMessages", 
    "_doRestoreFilter", 
    "_hasLimitedRestore", 
    "absolute_import", 
    "dependency", 
    "getTankmenRestoreInfo", 
    "itemgetter", 
    "operator", 
    "time", 
    "time_utils"
  ]
}

### gui.game_control.restore_contoller.AccountSettings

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

### gui.game_control.restore_contoller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.AccountSettings"
}

### gui.game_control.restore_contoller.DEFAULT_MAX_TANKMEN_BUFFER_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.restore_contoller.GUI_ITEM_TYPE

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

### gui.game_control.restore_contoller.IItemsCache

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

### gui.game_control.restore_contoller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

### gui.game_control.restore_contoller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

### gui.game_control.restore_contoller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

### gui.game_control.restore_contoller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

### gui.game_control.restore_contoller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

### gui.game_control.restore_contoller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

### gui.game_control.restore_contoller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.restore_contoller.IItemsCache"
}

### gui.game_control.restore_contoller.IRestoreController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.restore_contoller.IRestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.IRestoreController"
}

### gui.game_control.restore_contoller.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.IRestoreController"
}

### gui.game_control.restore_contoller.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.IRestoreController"
}

### gui.game_control.restore_contoller.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.IRestoreController"
}

### gui.game_control.restore_contoller.IntCDProtectionRequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

### gui.game_control.restore_contoller.LAST_RESTORE_NOTIFICATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.restore_contoller.Notifiable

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

### gui.game_control.restore_contoller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.Notifiable"
}

### gui.game_control.restore_contoller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.Notifiable"
}

### gui.game_control.restore_contoller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.Notifiable"
}

### gui.game_control.restore_contoller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.Notifiable"
}

### gui.game_control.restore_contoller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.Notifiable"
}

### gui.game_control.restore_contoller.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.game_control.restore_contoller.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.PeriodicNotifier"
}

### gui.game_control.restore_contoller.RestoreController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_RestoreController__checkLimitedRestoreNotification", 
    "_RestoreController__clearRestoreTimeNotifyCallback", 
    "_RestoreController__getClosestTankmanUpdateTime", 
    "_RestoreController__notifyRestoreTime", 
    "_RestoreController__startRestoreTimeNotifyCallback", 
    "_RestoreController__updateTankmenList", 
    "_stop", 
    "_update", 
    "fini", 
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "init", 
    "itemsCache", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited"
  ], 
  "bases": [
    "skeletons.gui.game_control.IRestoreController", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.game_control.restore_contoller.RestoreController._RestoreController__checkLimitedRestoreNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController._RestoreController__clearRestoreTimeNotifyCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController._RestoreController__getClosestTankmanUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController._RestoreController__notifyRestoreTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController._RestoreController__startRestoreTimeNotifyCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController._RestoreController__updateTankmenList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController._update

- Kind: method
- Signature: (self, _, invalidItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller.RestoreController.onLobbyInited

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.restore_contoller.RestoreController"
}

### gui.game_control.restore_contoller._doRestoreFilter

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.restore_contoller._hasLimitedRestore

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.restore_contoller.getTankmenRestoreInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.restore_contoller.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — DECLARES_METHOD → gui.game_control.restore_contoller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.restore_contoller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.restore_contoller.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.restore_contoller.IItemsCache — DECLARES_METHOD → gui.game_control.restore_contoller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.restore_contoller.IItemsCache — DECLARES_METHOD → gui.game_control.restore_contoller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.restore_contoller.IItemsCache — DECLARES_METHOD → gui.game_control.restore_contoller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.restore_contoller.IItemsCache — DECLARES_METHOD → gui.game_control.restore_contoller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.restore_contoller.IItemsCache — DECLARES_PROPERTY → gui.game_control.restore_contoller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.restore_contoller.IItemsCache — DECLARES_PROPERTY → gui.game_control.restore_contoller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.restore_contoller.IItemsCache — DECLARES_PROPERTY → gui.game_control.restore_contoller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.restore_contoller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.restore_contoller.IRestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.game_control.restore_contoller.IRestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.game_control.restore_contoller.IRestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.game_control.restore_contoller.IRestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.game_control.restore_contoller.IRestoreController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.restore_contoller.IntCDProtectionRequestCriteria — INHERITS → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- gui.game_control.restore_contoller.Notifiable — DECLARES_METHOD → gui.game_control.restore_contoller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.restore_contoller.Notifiable — DECLARES_METHOD → gui.game_control.restore_contoller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.restore_contoller.Notifiable — DECLARES_METHOD → gui.game_control.restore_contoller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.restore_contoller.Notifiable — DECLARES_METHOD → gui.game_control.restore_contoller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.restore_contoller.Notifiable — DECLARES_METHOD → gui.game_control.restore_contoller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.restore_contoller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.restore_contoller.PeriodicNotifier — DECLARES_METHOD → gui.game_control.restore_contoller.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.restore_contoller.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController._RestoreController__checkLimitedRestoreNotification (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController._RestoreController__clearRestoreTimeNotifyCallback (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController._RestoreController__getClosestTankmanUpdateTime (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController._RestoreController__notifyRestoreTime (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController._RestoreController__startRestoreTimeNotifyCallback (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController._RestoreController__updateTankmenList (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController._stop (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController._update (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController.fini (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController.init (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController.onConnected (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController.onDisconnected (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — DECLARES_METHOD → gui.game_control.restore_contoller.RestoreController.onLobbyInited (Runtime class dictionary)
- gui.game_control.restore_contoller.RestoreController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.restore_contoller.RestoreController — INHERITS → skeletons.gui.game_control.IRestoreController (Runtime class __bases__)
- gui.game_control.restore_contoller.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.restore_contoller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.restore_contoller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.restore_contoller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.restore_contoller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.restore_contoller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.restore_contoller — IMPORTS → operator (Runtime module namespace reference)
- gui.game_control.restore_contoller — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:53Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 107 relationships.
