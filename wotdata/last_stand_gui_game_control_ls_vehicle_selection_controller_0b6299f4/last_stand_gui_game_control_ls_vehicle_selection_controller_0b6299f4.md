# last_stand.gui.game_control.ls_vehicle_selection_controller runtime API

- Module: last_stand.gui.game_control.ls_vehicle_selection_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:02Z
- Symbols: 119
- Resources: 0

## Runtime symbols

### last_stand.gui.game_control.ls_vehicle_selection_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AccountSettings", 
    "AccountSettingsKeys", 
    "BigWorld", 
    "CURRENT_VEHICLE", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILSController", 
    "ILSVehicleSelectionController", 
    "LAST_STAND_ARENA_BONUS_TYPES", 
    "LSVehicleSelectionController", 
    "absolute_import", 
    "collectIgnoredModeForAutoSelectVehicle", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "getSettings", 
    "prbEntityProperty", 
    "setSettings", 
    "vehicleComparisonKey"
  ]
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings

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

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.CURRENT_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache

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

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectModeVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_LSVehicleSelectionController__consumeReturnFromBattle", 
    "_LSVehicleSelectionController__getFavoriteVehInvID", 
    "_LSVehicleSelectionController__onCurrentVehicleChanged", 
    "_itemsCache", 
    "_lsCtrl", 
    "activate", 
    "deactivate", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "prbEntity", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__consumeReturnFromBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__getFavoriteVehInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.selectModeVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.selectVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.collectIgnoredModeForAutoSelectVehicle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.g_currentVehicle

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

### last_stand.gui.game_control.ls_vehicle_selection_controller.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.setSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_vehicle_selection_controller.vehicleComparisonKey

- Kind: function
- Signature: (vehicle)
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

- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._getValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._readSection (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._readUserSection (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings._setValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearCache (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.convert (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getCounters (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFavorites (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilter (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getManualData (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getNotifications (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.rebindKey (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setCounters (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setFavorites (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setFilter (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setManualData (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setNotifications (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_vehicle_selection_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.ILSVehicleSelectionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__consumeReturnFromBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__getFavoriteVehInvID (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController._LSVehicleSelectionController__onCurrentVehicleChanged (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController.prbEntity (Runtime property descriptor)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.LSVehicleSelectionController — INHERITS → last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- last_stand.gui.game_control.ls_vehicle_selection_controller — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.game_control.ls_vehicle_selection_controller — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.game_control.ls_vehicle_selection_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.game_control.ls_vehicle_selection_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:02Z | runtime_introspection | Read-only REPL inventory: 119 symbols and 120 relationships.
