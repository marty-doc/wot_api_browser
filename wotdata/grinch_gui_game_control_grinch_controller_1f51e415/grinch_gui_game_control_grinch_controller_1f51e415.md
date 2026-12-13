# grinch.gui.game_control.grinch_controller runtime API

- Module: grinch.gui.game_control.grinch_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:32Z
- Symbols: 226
- Resources: 0

## Runtime symbols

### grinch.gui.game_control.grinch_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "AccountSettings", 
    "CURRENT_VEHICLE", 
    "Configs", 
    "Event", 
    "EventStates", 
    "FUNCTIONAL_FLAG", 
    "GrinchConfig", 
    "GrinchController", 
    "GrinchPrbRandomHintManager", 
    "IGlobalListener", 
    "IGrinchController", 
    "ILobbyContext", 
    "ISystemMessages", 
    "Notifiable", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PeriodType", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "R", 
    "SCH_CLIENT_MSG_TYPE", 
    "SeasonProvider", 
    "SimpleNotifier", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getServerUTCTime", 
    "isEndedEventNotificationShown", 
    "isFinishedNotificationShown", 
    "isStartEventNotificationShown", 
    "logging", 
    "makeTupleByDict", 
    "setEndedEventNotificationShown", 
    "setFinishedNotificationShown", 
    "setStartEventNotificationShown", 
    "showDefaultHangar", 
    "time_utils", 
    "typing"
  ]
}

### grinch.gui.game_control.grinch_controller.AccountSettings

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

### grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.AccountSettings"
}

### grinch.gui.game_control.grinch_controller.CURRENT_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.game_control.grinch_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "GRINCH_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.game_control.grinch_controller.EventStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLES_FINISH", 
    "ENDED", 
    "RESUME", 
    "START", 
    "SUSPEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.game_control.grinch_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.game_control.grinch_controller.GrinchConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "grinch.helpers.server_settings.GrinchConfig"
  ]
}

### grinch.gui.game_control.grinch_controller.GrinchConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchConfig"
}

### grinch.gui.game_control.grinch_controller.GrinchConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchConfig"
}

### grinch.gui.game_control.grinch_controller.GrinchConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchConfig"
}

### grinch.gui.game_control.grinch_controller.GrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_GrinchController__checkForAvailabilityUpdate", 
    "_GrinchController__clear", 
    "_GrinchController__dispatchEventStateNotification", 
    "_GrinchController__getNotificationTimer", 
    "_GrinchController__getTimer", 
    "_GrinchController__lobbyContext", 
    "_GrinchController__onPrbDispatcherCreated", 
    "_GrinchController__onServerSettingsChanged", 
    "_GrinchController__resetTimer", 
    "_GrinchController__showNotification", 
    "_GrinchController__systemMessages", 
    "_GrinchController__timerUpdate", 
    "_GrinchController__updateEventBattlesSettings", 
    "fini", 
    "getAllSeasonsEndDate", 
    "getConfig", 
    "getModeSettings", 
    "getSquadConfig", 
    "getStartDate", 
    "getTimeTillNextBattlesStart", 
    "init", 
    "isAvailable", 
    "isBattlesPossible", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "grinch.skeletons.battle_controller.IGrinchController", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__checkForAvailabilityUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__dispatchEventStateNotification

- Kind: method
- Signature: (self, eventType, periodInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__getNotificationTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__getTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__onPrbDispatcherCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__showNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__updateEventBattlesSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.getAllSeasonsEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.getTimeTillNextBattlesStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.onLobbyInited

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.selectMode

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchController.selectRandomMode

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchController"
}

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillPrbHintTexts", 
    "_fillPrbImgs", 
    "getHintImagePath", 
    "getHintText", 
    "incrementIndexes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager._fillPrbHintTexts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager"
}

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager._fillPrbImgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager"
}

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.getHintImagePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager"
}

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.getHintText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager"
}

### grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.incrementIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager"
}

### grinch.gui.game_control.grinch_controller.IGlobalListener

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

### grinch.gui.game_control.grinch_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGlobalListener"
}

### grinch.gui.game_control.grinch_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGlobalListener"
}

### grinch.gui.game_control.grinch_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGlobalListener"
}

### grinch.gui.game_control.grinch_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGlobalListener"
}

### grinch.gui.game_control.grinch_controller.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.game_control.grinch_controller.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.IGrinchController"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext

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

### grinch.gui.game_control.grinch_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ILobbyContext"
}

### grinch.gui.game_control.grinch_controller.ISystemMessages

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

### grinch.gui.game_control.grinch_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ISystemMessages"
}

### grinch.gui.game_control.grinch_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ISystemMessages"
}

### grinch.gui.game_control.grinch_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.grinch_controller.ISystemMessages"
}

### grinch.gui.game_control.grinch_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ISystemMessages"
}

### grinch.gui.game_control.grinch_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.ISystemMessages"
}

### grinch.gui.game_control.grinch_controller.Notifiable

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

### grinch.gui.game_control.grinch_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.Notifiable"
}

### grinch.gui.game_control.grinch_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.Notifiable"
}

### grinch.gui.game_control.grinch_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.Notifiable"
}

### grinch.gui.game_control.grinch_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.Notifiable"
}

### grinch.gui.game_control.grinch_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.Notifiable"
}

### grinch.gui.game_control.grinch_controller.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.game_control.grinch_controller.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.game_control.grinch_controller.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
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

### grinch.gui.game_control.grinch_controller.PrbAction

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

### grinch.gui.game_control.grinch_controller.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.game_control.grinch_controller.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.game_control.grinch_controller.SeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### grinch.gui.game_control.grinch_controller.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SeasonProvider"
}

### grinch.gui.game_control.grinch_controller.SimpleNotifier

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

### grinch.gui.game_control.grinch_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.grinch_controller.SimpleNotifier"
}

### grinch.gui.game_control.grinch_controller.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.game_control.grinch_controller._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### grinch.gui.game_control.grinch_controller.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.game_control.grinch_controller.g_currentVehicle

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

### grinch.gui.game_control.grinch_controller.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### grinch.gui.game_control.grinch_controller.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.game_control.grinch_controller.isEndedEventNotificationShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.game_control.grinch_controller.isFinishedNotificationShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.game_control.grinch_controller.isStartEventNotificationShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.game_control.grinch_controller.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.game_control.grinch_controller.setEndedEventNotificationShown

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.game_control.grinch_controller.setFinishedNotificationShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.game_control.grinch_controller.setStartEventNotificationShown

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.game_control.grinch_controller.showDefaultHangar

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

- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings._getValue (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings._readSection (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings._readUserSection (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings._setValue (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.clearCache (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.convert (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getCounters (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getFavorites (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getFilter (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getManualData (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getNotifications (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.rebindKey (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setCounters (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setFavorites (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setFilter (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setManualData (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setNotifications (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.EventStates — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchConfig — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchConfig.asDict (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchConfig — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchConfig.defaults (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchConfig — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchConfig.replace (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchConfig — INHERITS → grinch.helpers.server_settings.GrinchConfig (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__checkForAvailabilityUpdate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__clear (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__dispatchEventStateNotification (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__getNotificationTimer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__getTimer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__onPrbDispatcherCreated (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__onServerSettingsChanged (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__resetTimer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__showNotification (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__timerUpdate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController._GrinchController__updateEventBattlesSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.fini (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.getAllSeasonsEndDate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.getConfig (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.getModeSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.getTimeTillNextBattlesStart (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.init (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.isBattlesPossible (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.onAccountBecomePlayer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.onLobbyInited (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.onPrbEntitySwitched (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.selectMode (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchController — DECLARES_PROPERTY → grinch.gui.game_control.grinch_controller.GrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.game_control.grinch_controller.GrinchController — INHERITS → grinch.skeletons.battle_controller.IGrinchController (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchController — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager._fillPrbHintTexts (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager._fillPrbImgs (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.getHintImagePath (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.getHintText (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager.incrementIndexes (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.GrinchPrbRandomHintManager — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGlobalListener — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGlobalListener — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGlobalListener — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGlobalListener — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.IGrinchController — DECLARES_PROPERTY → grinch.gui.game_control.grinch_controller.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.game_control.grinch_controller.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.clear (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.update (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_PROPERTY → grinch.gui.game_control.grinch_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- grinch.gui.game_control.grinch_controller.ILobbyContext — DECLARES_PROPERTY → grinch.gui.game_control.grinch_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- grinch.gui.game_control.grinch_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.ISystemMessages — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ISystemMessages.destroy (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ISystemMessages — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ISystemMessages.init (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ISystemMessages — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ISystemMessages — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.ISystemMessages — DECLARES_PROPERTY → grinch.gui.game_control.grinch_controller.ISystemMessages.proto (Runtime property descriptor)
- grinch.gui.game_control.grinch_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.Notifiable — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.Notifiable.addNotificator (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.Notifiable — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.Notifiable.addNotificators (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.Notifiable — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.Notifiable.clearNotification (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.Notifiable — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.Notifiable.startNotification (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.Notifiable — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.Notifiable.stopNotification (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider._createSeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider._getHostList (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getSeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.getTimer (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.SimpleNotifier — DECLARES_METHOD → grinch.gui.game_control.grinch_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- grinch.gui.game_control.grinch_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.game_control.grinch_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.game_control.grinch_controller — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- grinch.gui.game_control.grinch_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- grinch.gui.game_control.grinch_controller — IMPORTS → Event (Runtime module namespace reference)
- grinch.gui.game_control.grinch_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.game_control.grinch_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- grinch.gui.game_control.grinch_controller — IMPORTS → logging (Runtime module namespace reference)
- grinch.gui.game_control.grinch_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:57Z | runtime_introspection | Read-only REPL inventory: 226 symbols and 231 relationships.
