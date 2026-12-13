# gui.game_control.referral_program_controller runtime API

- Module: gui.game_control.referral_program_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:08Z
- Symbols: 216
- Resources: 0

## Runtime symbols

### gui.game_control.referral_program_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "AccountSettings", 
    "Configs", 
    "CustomActionsKeeper", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameWindowController", 
    "IAppLoader", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IReferralProgramController", 
    "ISettingsCore", 
    "LUI_RULES", 
    "POP_UP_CRITERIA", 
    "REFERRAL_COUNTER", 
    "ReferralProgramController", 
    "SFViewLoadParams", 
    "SUBVIEW_SOUND_SPACE", 
    "UI_STORAGE_KEYS", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "createReferralWebHandlers", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "getReferralProgramURL", 
    "isCurrentUserRecruit", 
    "logging", 
    "showHangar"
  ]
}

### gui.game_control.referral_program_controller.AccountSettings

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

### gui.game_control.referral_program_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

### gui.game_control.referral_program_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.referral_program_controller.CustomActionsKeeper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CustomActionsKeeper__actions", 
    "getAction", 
    "invoke", 
    "registerAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.referral_program_controller.CustomActionsKeeper.getAction

- Kind: method
- Signature: (cls, actionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.CustomActionsKeeper"
}

### gui.game_control.referral_program_controller.CustomActionsKeeper.invoke

- Kind: method
- Signature: (cls, actor, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.CustomActionsKeeper"
}

### gui.game_control.referral_program_controller.CustomActionsKeeper.registerAction

- Kind: method
- Signature: (cls, actionId, actionHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.CustomActionsKeeper"
}

### gui.game_control.referral_program_controller.EVENT_BUS_SCOPE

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

### gui.game_control.referral_program_controller.Event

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

### gui.game_control.referral_program_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.Event"
}

### gui.game_control.referral_program_controller.GameWindowController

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

### gui.game_control.referral_program_controller.GameWindowController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController._openWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController._showWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController.getUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController.hideWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.GameWindowController.showWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

### gui.game_control.referral_program_controller.IAppLoader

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

### gui.game_control.referral_program_controller.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

### gui.game_control.referral_program_controller.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.referral_program_controller.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

### gui.game_control.referral_program_controller.ILobbyContext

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

### gui.game_control.referral_program_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

### gui.game_control.referral_program_controller.IReferralProgramController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getBubbleCount", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onReferralProgramUpdated", 
    "onReferralStateChanged", 
    "setReferralHardDisabled", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.referral_program_controller.IReferralProgramController.getBubbleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

### gui.game_control.referral_program_controller.IReferralProgramController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

### gui.game_control.referral_program_controller.IReferralProgramController.isFirstIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

### gui.game_control.referral_program_controller.IReferralProgramController.isNewReferralSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

### gui.game_control.referral_program_controller.IReferralProgramController.setReferralHardDisabled

- Kind: method
- Signature: (self, isDisabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

### gui.game_control.referral_program_controller.IReferralProgramController.updateBubble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

### gui.game_control.referral_program_controller.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.referral_program_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

### gui.game_control.referral_program_controller.POP_UP_CRITERIA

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

### gui.game_control.referral_program_controller.REFERRAL_COUNTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.referral_program_controller.ReferralProgramController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_ReferralProgramController__appLoader", 
    "_ReferralProgramController__checkReferralState", 
    "_ReferralProgramController__getBrowserView", 
    "_ReferralProgramController__limitedUIController", 
    "_ReferralProgramController__lobbyContext", 
    "_ReferralProgramController__onReferralConfigChanged", 
    "_ReferralProgramController__onReferralProgramButtonClicked", 
    "_ReferralProgramController__onServerSettingsChanged", 
    "_ReferralProgramController__processButtonPress", 
    "_ReferralProgramController__resetBubbleCount", 
    "_ReferralProgramController__setButtonCirclesShown", 
    "_ReferralProgramController__setViewedSeason", 
    "_ReferralProgramController__settingsCore", 
    "_ReferralProgramController__updateBubbleEvent", 
    "_ReferralProgramController__updateBubbleVisibility", 
    "_ReferralProgramController__updateReferralState", 
    "_addListeners", 
    "_getUrl", 
    "_openWindow", 
    "_removeListeners", 
    "getBubbleCount", 
    "hideWindow", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "setReferralHardDisabled", 
    "showWindow", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_window_controller.GameWindowController", 
    "skeletons.gui.game_control.IReferralProgramController"
  ]
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__checkReferralState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__getBrowserView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onReferralConfigChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onReferralProgramButtonClicked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__processButtonPress

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__resetBubbleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__setButtonCirclesShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__setViewedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateBubbleEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateBubbleVisibility

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateReferralState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._openWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController.getBubbleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController.hideWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController.isFirstIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController.isNewReferralSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController.setReferralHardDisabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController.showWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.ReferralProgramController.updateBubble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

### gui.game_control.referral_program_controller.SFViewLoadParams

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

### gui.game_control.referral_program_controller.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.SFViewLoadParams"
}

### gui.game_control.referral_program_controller.SUBVIEW_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.game_control.referral_program_controller.UI_STORAGE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.referral_program_controller.VIEW_ALIAS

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

### gui.game_control.referral_program_controller.WindowLayer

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

### gui.game_control.referral_program_controller._logger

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

### gui.game_control.referral_program_controller.createReferralWebHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.referral_program_controller.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.referral_program_controller.getReferralProgramURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.referral_program_controller.isCurrentUserRecruit

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.referral_program_controller.showHangar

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

- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — DECLARES_METHOD → gui.game_control.referral_program_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.referral_program_controller.CustomActionsKeeper — DECLARES_METHOD → gui.game_control.referral_program_controller.CustomActionsKeeper.getAction (Runtime class dictionary)
- gui.game_control.referral_program_controller.CustomActionsKeeper — DECLARES_METHOD → gui.game_control.referral_program_controller.CustomActionsKeeper.invoke (Runtime class dictionary)
- gui.game_control.referral_program_controller.CustomActionsKeeper — DECLARES_METHOD → gui.game_control.referral_program_controller.CustomActionsKeeper.registerAction (Runtime class dictionary)
- gui.game_control.referral_program_controller.CustomActionsKeeper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.Event — DECLARES_METHOD → gui.game_control.referral_program_controller.Event.clear (Runtime class dictionary)
- gui.game_control.referral_program_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController._addListeners (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController._onSyncCompleted (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController._openWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController._removeListeners (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController._showWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController.fini (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController.getUrl (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController.hideWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController.onDisconnected (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController.onLobbyInited (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — DECLARES_METHOD → gui.game_control.referral_program_controller.GameWindowController.showWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController — INHERITS → skeletons.gui.game_control.IGameWindowController (Runtime class __bases__)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.attachCursor (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.changeSpace (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.createBattle (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.createLobby (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.detachCursor (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.fini (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.getApp (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.handleKey (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.init (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.showLobby (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — DECLARES_METHOD → gui.game_control.referral_program_controller.IAppLoader.syncCursor (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.referral_program_controller.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.referral_program_controller.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.referral_program_controller.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.referral_program_controller.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.referral_program_controller.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.referral_program_controller.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.referral_program_controller.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.referral_program_controller.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ILimitedUIController.isInited (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ILimitedUIController.version (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.referral_program_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.IReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- gui.game_control.referral_program_controller.IReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- gui.game_control.referral_program_controller.IReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- gui.game_control.referral_program_controller.IReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.IReferralProgramController.updateBubble (Runtime class dictionary)
- gui.game_control.referral_program_controller.IReferralProgramController — DECLARES_PROPERTY → gui.game_control.referral_program_controller.IReferralProgramController.isEnabled (Runtime property descriptor)
- gui.game_control.referral_program_controller.IReferralProgramController — DECLARES_PROPERTY → gui.game_control.referral_program_controller.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- gui.game_control.referral_program_controller.IReferralProgramController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.referral_program_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.referral_program_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.referral_program_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__checkReferralState (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__getBrowserView (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onReferralConfigChanged (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onReferralProgramButtonClicked (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__processButtonPress (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__resetBubbleCount (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__setButtonCirclesShown (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__setViewedSeason (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateBubbleEvent (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateBubbleVisibility (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateReferralState (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._addListeners (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._getUrl (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._openWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController._removeListeners (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController.getBubbleCount (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController.hideWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController.isFirstIndication (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController.onDisconnected (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController.showWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_METHOD → gui.game_control.referral_program_controller.ReferralProgramController.updateBubble (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ReferralProgramController.isEnabled (Runtime property descriptor)
- gui.game_control.referral_program_controller.ReferralProgramController — DECLARES_PROPERTY → gui.game_control.referral_program_controller.ReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- gui.game_control.referral_program_controller.ReferralProgramController — INHERITS → skeletons.gui.game_control.IReferralProgramController (Runtime class __bases__)
- gui.game_control.referral_program_controller.ReferralProgramController — INHERITS → skeletons.gui.game_window_controller.GameWindowController (Runtime class __bases__)
- gui.game_control.referral_program_controller.SFViewLoadParams — DECLARES_PROPERTY → gui.game_control.referral_program_controller.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.game_control.referral_program_controller.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.game_control.referral_program_controller.UI_STORAGE_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.referral_program_controller.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.referral_program_controller.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.referral_program_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.referral_program_controller — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.game_control.referral_program_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.referral_program_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.referral_program_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:52Z | runtime_introspection | Read-only REPL inventory: 216 symbols and 213 relationships.
