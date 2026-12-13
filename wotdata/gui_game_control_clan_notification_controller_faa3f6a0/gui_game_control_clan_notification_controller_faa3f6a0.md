# gui.game_control.clan_notification_controller runtime API

- Module: gui.game_control.clan_notification_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:00Z
- Symbols: 194
- Resources: 0

## Runtime symbols

### gui.game_control.clan_notification_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountSettings", 
    "CLAN_NEWS_SEEN", 
    "CLAN_NOTIFICATION_COUNTERS", 
    "ClanNotificationController", 
    "ClansConfig", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameWindowController", 
    "IAppLoader", 
    "IClanNotificationController", 
    "ILobbyContext", 
    "IWebController", 
    "MethodsRules", 
    "POP_UP_CRITERIA", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "createNotificationWebHandlers", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getClanQuestURL", 
    "logging"
  ]
}

### gui.game_control.clan_notification_controller.AccountSettings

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

### gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.AccountSettings"
}

### gui.game_control.clan_notification_controller.CLAN_NEWS_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.clan_notification_controller.CLAN_NOTIFICATION_COUNTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.clan_notification_controller.ClanNotificationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CLAN_NEWS_ALIAS", 
    "DEPRECATED_ALIASES", 
    "_ClanNotificationController__addListeners", 
    "_ClanNotificationController__appLoader", 
    "_ClanNotificationController__clansCtrl", 
    "_ClanNotificationController__getBrowserView", 
    "_ClanNotificationController__lobbyContext", 
    "_ClanNotificationController__onServerSettingsChange", 
    "_ClanNotificationController__processClanNewsNotification", 
    "_ClanNotificationController__removeListeners", 
    "_getUrl", 
    "_openWindow", 
    "getCounters", 
    "hideWindow", 
    "newsCounter", 
    "onAvatarBecomePlayer", 
    "onLobbyInited", 
    "resetCounters", 
    "setCounters", 
    "showWindow"
  ], 
  "bases": [
    "skeletons.gui.game_window_controller.GameWindowController", 
    "skeletons.gui.game_control.IClanNotificationController", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__getBrowserView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__processClanNewsNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController._openWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController.getCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController.hideWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController.newsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController.onLobbyInited

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController.resetCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController.setCounters

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClanNotificationController.showWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ClanNotificationController"
}

### gui.game_control.clan_notification_controller.ClansConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CLAN_SUPPLY_ENABLED", 
    "CRAFT_MACHINE_URL", 
    "NOTIFICATION_ENABLED", 
    "NOTIFICATION_START_TIME", 
    "ON_ENTER_CLAN_BONUS", 
    "QUEST_URL", 
    "SECTION_NAME", 
    "STRONGHOLD_EVENT_BATTLE_MODE", 
    "STRONGHOLD_EVENT_ENABLED", 
    "STRONGHOLD_EVENT_URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.clan_notification_controller.EVENT_BUS_SCOPE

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

### gui.game_control.clan_notification_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.game_control.clan_notification_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.Event"
}

### gui.game_control.clan_notification_controller.GameWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_addListeners", 
    "_onSyncCompleted", 
    "_openWindow", 
    "_removeListeners", 
    "_showWindow", 
    "eventsCache", 
    "fini", 
    "getUrl", 
    "hideWindow", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "showWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameWindowController"
  ]
}

### gui.game_control.clan_notification_controller.GameWindowController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController._openWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController._showWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController.getUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController.hideWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.GameWindowController.showWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.GameWindowController"
}

### gui.game_control.clan_notification_controller.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.clan_notification_controller.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IAppLoader"
}

### gui.game_control.clan_notification_controller.IClanNotificationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.clan_notification_controller.IClanNotificationController.getCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IClanNotificationController"
}

### gui.game_control.clan_notification_controller.IClanNotificationController.resetCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IClanNotificationController"
}

### gui.game_control.clan_notification_controller.IClanNotificationController.setCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IClanNotificationController"
}

### gui.game_control.clan_notification_controller.ILobbyContext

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

### gui.game_control.clan_notification_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.ILobbyContext"
}

### gui.game_control.clan_notification_controller.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.clan_notification_controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.IWebController"
}

### gui.game_control.clan_notification_controller.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.clan_notification_controller.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

### gui.game_control.clan_notification_controller.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

### gui.game_control.clan_notification_controller.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

### gui.game_control.clan_notification_controller.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

### gui.game_control.clan_notification_controller.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

### gui.game_control.clan_notification_controller.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

### gui.game_control.clan_notification_controller.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_notification_controller.MethodsRules"
}

### gui.game_control.clan_notification_controller.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.clan_notification_controller.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.game_control.clan_notification_controller.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_notification_controller.SFViewLoadParams"
}

### gui.game_control.clan_notification_controller.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.game_control.clan_notification_controller.WindowLayer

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

### gui.game_control.clan_notification_controller._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.game_control.clan_notification_controller.createNotificationWebHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.clan_notification_controller.getClanQuestURL

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — DECLARES_METHOD → gui.game_control.clan_notification_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.clan_notification_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__addListeners (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__getBrowserView (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__onServerSettingsChange (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__processClanNewsNotification (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController._ClanNotificationController__removeListeners (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController._getUrl (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController._openWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController.getCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController.hideWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController.onLobbyInited (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController.resetCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController.setCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.ClanNotificationController.showWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ClanNotificationController — DECLARES_PROPERTY → gui.game_control.clan_notification_controller.ClanNotificationController.newsCounter (Runtime property descriptor)
- gui.game_control.clan_notification_controller.ClanNotificationController — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ClanNotificationController — INHERITS → skeletons.gui.game_control.IClanNotificationController (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ClanNotificationController — INHERITS → skeletons.gui.game_window_controller.GameWindowController (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ClansConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.Event — DECLARES_METHOD → gui.game_control.clan_notification_controller.Event.clear (Runtime class dictionary)
- gui.game_control.clan_notification_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController._addListeners (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController._onSyncCompleted (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController._openWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController._removeListeners (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController._showWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController.fini (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController.getUrl (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController.hideWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController.onDisconnected (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController.onLobbyInited (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — DECLARES_METHOD → gui.game_control.clan_notification_controller.GameWindowController.showWindow (Runtime class dictionary)
- gui.game_control.clan_notification_controller.GameWindowController — INHERITS → skeletons.gui.game_control.IGameWindowController (Runtime class __bases__)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.attachCursor (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.changeSpace (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.createBattle (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.createLobby (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.detachCursor (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.fini (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.getApp (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.handleKey (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.init (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.showLobby (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — DECLARES_METHOD → gui.game_control.clan_notification_controller.IAppLoader.syncCursor (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.IClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IClanNotificationController.getCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IClanNotificationController.resetCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IClanNotificationController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IClanNotificationController.setCounters (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IClanNotificationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.clan_notification_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.clan_notification_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.clan_notification_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.clan_notification_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.clan_notification_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.addListener (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.changeState (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.fini (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.init (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.login (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.start (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.stop (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_METHOD → gui.game_control.clan_notification_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.clan_notification_controller.IWebController — DECLARES_PROPERTY → gui.game_control.clan_notification_controller.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.clan_notification_controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.MethodsRules — DECLARES_METHOD → gui.game_control.clan_notification_controller.MethodsRules.clear (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules — DECLARES_METHOD → gui.game_control.clan_notification_controller.MethodsRules.delay (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules — DECLARES_METHOD → gui.game_control.clan_notification_controller.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules — DECLARES_METHOD → gui.game_control.clan_notification_controller.MethodsRules.isSkipable (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules — DECLARES_METHOD → gui.game_control.clan_notification_controller.MethodsRules.processDelayer (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules — DECLARES_METHOD → gui.game_control.clan_notification_controller.MethodsRules.skip (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules — DECLARES_METHOD → gui.game_control.clan_notification_controller.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.game_control.clan_notification_controller.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_notification_controller.SFViewLoadParams — DECLARES_PROPERTY → gui.game_control.clan_notification_controller.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.game_control.clan_notification_controller.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.game_control.clan_notification_controller.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.clan_notification_controller.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.clan_notification_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.clan_notification_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.clan_notification_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.clan_notification_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:44Z | runtime_introspection | Read-only REPL inventory: 194 symbols and 194 relationships.
