# gui.game_control.mapbox_controller runtime API

- Module: gui.game_control.mapbox_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:05Z
- Symbols: 406
- Resources: 0

## Runtime symbols

### gui.game_control.mapbox_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "AccountSettings", 
    "AsyncReturn", 
    "BigWorld", 
    "BrokenPromiseError", 
    "Configs", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "IEventsCache", 
    "IGlobalListener", 
    "ILobbyContext", 
    "IMapboxController", 
    "ISystemMessages", 
    "IWebController", 
    "MAPBOX_PROGRESSION", 
    "MapData", 
    "MapboxCompleteSurveyCtx", 
    "MapboxController", 
    "MapboxProgressionCtx", 
    "MapboxProgressionDataProvider", 
    "MapboxSettingsManager", 
    "MapboxSurveyManager", 
    "Notifiable", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PrbAction", 
    "PrimeTimeStatus", 
    "ProgressionData", 
    "QUESTS_ALIASES", 
    "QUEUE_TYPE", 
    "RewardData", 
    "SELECTOR_BATTLE_TYPES", 
    "SeasonProvider", 
    "SelectorBattleTypesUtils", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_LAST_PERIOD", 
    "_RESTART_PROGRESSION_DELAY", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "await_callback", 
    "caches", 
    "convertTimeFromISO", 
    "dependency", 
    "formatMapboxBonuses", 
    "iteritems", 
    "logging", 
    "mapbox_helpers", 
    "namedtuple", 
    "partial", 
    "prb_getters", 
    "random", 
    "server_settings", 
    "setBattleTypeAsUnknown", 
    "showBrowserOverlayView", 
    "showMapboxIntro", 
    "showMapboxPrimeTimeWindow", 
    "showMapboxSurvey", 
    "time_utils", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.game_control.mapbox_controller.AccountSettings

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

### gui.game_control.mapbox_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

### gui.game_control.mapbox_controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.game_control.mapbox_controller.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.game_control.mapbox_controller.Configs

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

### gui.game_control.mapbox_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.game_control.mapbox_controller.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.mapbox_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

### gui.game_control.mapbox_controller.IGlobalListener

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

### gui.game_control.mapbox_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IGlobalListener"
}

### gui.game_control.mapbox_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IGlobalListener"
}

### gui.game_control.mapbox_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IGlobalListener"
}

### gui.game_control.mapbox_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IGlobalListener"
}

### gui.game_control.mapbox_controller.ILobbyContext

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

### gui.game_control.mapbox_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

### gui.game_control.mapbox_controller.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.mapbox_controller.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

### gui.game_control.mapbox_controller.ISystemMessages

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

### gui.game_control.mapbox_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ISystemMessages"
}

### gui.game_control.mapbox_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ISystemMessages"
}

### gui.game_control.mapbox_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ISystemMessages"
}

### gui.game_control.mapbox_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ISystemMessages"
}

### gui.game_control.mapbox_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ISystemMessages"
}

### gui.game_control.mapbox_controller.IWebController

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

### gui.game_control.mapbox_controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

### gui.game_control.mapbox_controller.MAPBOX_PROGRESSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.mapbox_controller.MapData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MapData(progress, total, passed)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "passed", 
    "progress", 
    "total"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.mapbox_controller.MapData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

### gui.game_control.mapbox_controller.MapData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MapData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

### gui.game_control.mapbox_controller.MapData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MapData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

### gui.game_control.mapbox_controller.MapData.passed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

### gui.game_control.mapbox_controller.MapData.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

### gui.game_control.mapbox_controller.MapData.total

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getRequestType", 
    "getSurveyData", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx"
}

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.getSurveyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx"
}

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx"
}

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx"
}

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx"
}

### gui.game_control.mapbox_controller.MapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_MapboxController__doSelectRandomPrb", 
    "_MapboxController__eventAvailabilityUpdate", 
    "_MapboxController__lobbyContext", 
    "_MapboxController__modeEntered", 
    "_MapboxController__onServerSettingsChanged", 
    "_MapboxController__onUnitJoined", 
    "_MapboxController__selectRandomBattle", 
    "_MapboxController__stopSubsystems", 
    "_MapboxController__systemMessages", 
    "_MapboxController__timerUpdate", 
    "_MapboxController__updateMode", 
    "_MapboxController__updateSavedTab", 
    "_MapboxController__webCtrl", 
    "addProgressionListener", 
    "addVisitedMap", 
    "fini", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getEventEndTimestamp", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "init", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "storeCycle", 
    "surveyManager"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "skeletons.gui.game_control.IMapboxController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.game_control.mapbox_controller.MapboxController._MapboxController__doSelectRandomPrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController._MapboxController__eventAvailabilityUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController._MapboxController__modeEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController._MapboxController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController._MapboxController__onUnitJoined

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController._MapboxController__selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController._MapboxController__stopSubsystems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController._MapboxController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController._MapboxController__updateMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController._MapboxController__updateSavedTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.forceUpdateProgressData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.handleSurveyCompleted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.selectMapboxBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.MapboxController"
}

### gui.game_control.mapbox_controller.MapboxProgressionCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.game_control.mapbox_controller.MapboxProgressionCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionCtx"
}

### gui.game_control.mapbox_controller.MapboxProgressionCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionCtx"
}

### gui.game_control.mapbox_controller.MapboxProgressionCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionCtx"
}

### gui.game_control.mapbox_controller.MapboxProgressionCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionCtx"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_MapboxProgressionDataProvider__eventsCache", 
    "_MapboxProgressionDataProvider__getProgressionRestartTimeWithRandomDelay", 
    "_MapboxProgressionDataProvider__isShuttingDown", 
    "_MapboxProgressionDataProvider__isStarted", 
    "_MapboxProgressionDataProvider__isSyncing", 
    "_MapboxProgressionDataProvider__lobbyContext", 
    "_MapboxProgressionDataProvider__mapboxCtrl", 
    "_MapboxProgressionDataProvider__onServerSettingsChanged", 
    "_MapboxProgressionDataProvider__onSyncCompleted", 
    "_MapboxProgressionDataProvider__progressionData", 
    "_MapboxProgressionDataProvider__randomRestartProgressionDelay", 
    "_MapboxProgressionDataProvider__request", 
    "_MapboxProgressionDataProvider__restartNotifier", 
    "_MapboxProgressionDataProvider__timerUpdate", 
    "_MapboxProgressionDataProvider__webCtrl", 
    "fini", 
    "forceUpdateProgressData", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getRestartTimer", 
    "getTimer", 
    "init", 
    "onProgressionDataUpdated", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__getProgressionRestartTimeWithRandomDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__onSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.forceUpdateProgressData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getRestartTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

### gui.game_control.mapbox_controller.MapboxSettingsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_MapboxSettingsManager__settings", 
    "addVisitedMap", 
    "clearSettings", 
    "getPrevBattlesPlayed", 
    "isMapVisited", 
    "setPrevBattlesPlayed", 
    "start", 
    "stop", 
    "storeCycle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.mapbox_controller.MapboxSettingsManager.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

### gui.game_control.mapbox_controller.MapboxSettingsManager.clearSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

### gui.game_control.mapbox_controller.MapboxSettingsManager.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

### gui.game_control.mapbox_controller.MapboxSettingsManager.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

### gui.game_control.mapbox_controller.MapboxSettingsManager.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

### gui.game_control.mapbox_controller.MapboxSettingsManager.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

### gui.game_control.mapbox_controller.MapboxSettingsManager.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

### gui.game_control.mapbox_controller.MapboxSettingsManager.storeCycle

- Kind: method
- Signature: (self, isActive, cycleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_MapboxSurveyManager__clearSavedAnswers", 
    "_MapboxSurveyManager__currentQuestionIdx", 
    "_MapboxSurveyManager__findQuestionToShow", 
    "_MapboxSurveyManager__isShownAllQuestions", 
    "_MapboxSurveyManager__mapId", 
    "_MapboxSurveyManager__processLinkedAnswers", 
    "_MapboxSurveyManager__questions", 
    "_MapboxSurveyManager__surveyData", 
    "_MapboxSurveyManager__surveyGroup", 
    "canContinue", 
    "clearSurvey", 
    "fini", 
    "getCurrentQuestionIdx", 
    "getMapId", 
    "getNextQuestion", 
    "getPreviousQuestion", 
    "getQuestion", 
    "getSelectedAnswers", 
    "getSurveyData", 
    "getSurveyGroup", 
    "getTotalQuestionsCount", 
    "resetSurvey", 
    "saveAnswers", 
    "startSurvey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__clearSavedAnswers

- Kind: method
- Signature: (self, questionsGlobalIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__findQuestionToShow

- Kind: method
- Signature: (self, questions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__isShownAllQuestions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__processLinkedAnswers

- Kind: method
- Signature: (self, surveyData, question, newAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.canContinue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.clearSurvey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.getCurrentQuestionIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.getMapId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.getNextQuestion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.getPreviousQuestion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.getQuestion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.getSelectedAnswers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.getSurveyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.getSurveyGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.getTotalQuestionsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.resetSurvey

- Kind: method
- Signature: (self, mapId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.saveAnswers

- Kind: method
- Signature: (self, questionId, answers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.MapboxSurveyManager.startSurvey

- Kind: method
- Signature: (self, mapId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

### gui.game_control.mapbox_controller.Notifiable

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

### gui.game_control.mapbox_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.Notifiable"
}

### gui.game_control.mapbox_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.Notifiable"
}

### gui.game_control.mapbox_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.Notifiable"
}

### gui.game_control.mapbox_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.Notifiable"
}

### gui.game_control.mapbox_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.Notifiable"
}

### gui.game_control.mapbox_controller.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.mapbox_controller.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.game_control.mapbox_controller.PrbAction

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

### gui.game_control.mapbox_controller.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.mapbox_controller.ProgressionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ProgressionData(surveys, rewards, minRank, totalBattles, nextSubstage)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "minRank", 
    "nextSubstage", 
    "rewards", 
    "surveys", 
    "totalBattles"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.mapbox_controller.ProgressionData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

### gui.game_control.mapbox_controller.ProgressionData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ProgressionData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

### gui.game_control.mapbox_controller.ProgressionData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ProgressionData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

### gui.game_control.mapbox_controller.ProgressionData.minRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

### gui.game_control.mapbox_controller.ProgressionData.nextSubstage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

### gui.game_control.mapbox_controller.ProgressionData.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

### gui.game_control.mapbox_controller.ProgressionData.surveys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

### gui.game_control.mapbox_controller.ProgressionData.totalBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

### gui.game_control.mapbox_controller.QUESTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.mapbox_controller.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.game_control.mapbox_controller.RewardData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RewardData(bonusList, status)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusList", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.mapbox_controller.RewardData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.RewardData"
}

### gui.game_control.mapbox_controller.RewardData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RewardData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.RewardData"
}

### gui.game_control.mapbox_controller.RewardData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RewardData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.RewardData"
}

### gui.game_control.mapbox_controller.RewardData.bonusList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.RewardData"
}

### gui.game_control.mapbox_controller.RewardData.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.RewardData"
}

### gui.game_control.mapbox_controller.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "HISTORICAL", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANKED", 
    "SORTIE", 
    "STORY_MODE", 
    "UNIT", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.mapbox_controller.SeasonProvider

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

### gui.game_control.mapbox_controller.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

### gui.game_control.mapbox_controller.SimpleNotifier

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

### gui.game_control.mapbox_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.SimpleNotifier"
}

### gui.game_control.mapbox_controller.TimerNotifier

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

### gui.game_control.mapbox_controller.TimerNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.mapbox_controller.TimerNotifier"
}

### gui.game_control.mapbox_controller.VIEW_ALIAS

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

### gui.game_control.mapbox_controller.WindowLayer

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

### gui.game_control.mapbox_controller._LAST_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.mapbox_controller._RESTART_PROGRESSION_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.mapbox_controller._logger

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

### gui.game_control.mapbox_controller.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.convertTimeFromISO

- Kind: function
- Signature: (timeStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.formatMapboxBonuses

- Kind: function
- Signature: (reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.mapbox_controller.setBattleTypeAsUnknown

- Kind: function
- Signature: (bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.showBrowserOverlayView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.showMapboxIntro

- Kind: function
- Signature: (closeCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.showMapboxPrimeTimeWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.showMapboxSurvey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.mapbox_controller.wg_await

- Kind: function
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

- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — DECLARES_METHOD → gui.game_control.mapbox_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.game_control.mapbox_controller.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.game_control.mapbox_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.mapbox_controller.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_METHOD → gui.game_control.mapbox_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.mapbox_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.mapbox_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.mapbox_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.mapbox_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.mapbox_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.mapbox_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.mapbox_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.mapbox_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.mapbox_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.mapbox_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.mapbox_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.mapbox_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.mapbox_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.mapbox_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.mapbox_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.mapbox_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.mapbox_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.mapbox_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.mapbox_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.mapbox_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.isActive (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.isEnabled (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.IMapboxController.showSurvey (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController — DECLARES_PROPERTY → gui.game_control.mapbox_controller.IMapboxController.surveyManager (Runtime property descriptor)
- gui.game_control.mapbox_controller.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.mapbox_controller.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.mapbox_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.mapbox_controller.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.mapbox_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.mapbox_controller.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.mapbox_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.mapbox_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.game_control.mapbox_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.mapbox_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.mapbox_controller.ISystemMessages — DECLARES_PROPERTY → gui.game_control.mapbox_controller.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.mapbox_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.addListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.changeState (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.fini (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.init (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.login (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.start (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.stop (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_METHOD → gui.game_control.mapbox_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController — DECLARES_PROPERTY → gui.game_control.mapbox_controller.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.mapbox_controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapData — DECLARES_METHOD → gui.game_control.mapbox_controller.MapData._asdict (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapData — DECLARES_METHOD → gui.game_control.mapbox_controller.MapData._make (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapData — DECLARES_METHOD → gui.game_control.mapbox_controller.MapData._replace (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapData — DECLARES_PROPERTY → gui.game_control.mapbox_controller.MapData.passed (Runtime property descriptor)
- gui.game_control.mapbox_controller.MapData — DECLARES_PROPERTY → gui.game_control.mapbox_controller.MapData.progress (Runtime property descriptor)
- gui.game_control.mapbox_controller.MapData — DECLARES_PROPERTY → gui.game_control.mapbox_controller.MapData.total (Runtime property descriptor)
- gui.game_control.mapbox_controller.MapData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.getRequestType (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.getSurveyData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isCaching (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isClanSyncRequired (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController._MapboxController__doSelectRandomPrb (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController._MapboxController__eventAvailabilityUpdate (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController._MapboxController__modeEntered (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController._MapboxController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController._MapboxController__onUnitJoined (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController._MapboxController__selectRandomBattle (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController._MapboxController__stopSubsystems (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController._MapboxController__timerUpdate (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController._MapboxController__updateMode (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController._MapboxController__updateSavedTab (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.addProgressionListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.addVisitedMap (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.fini (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.getAlertBlock (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.getModeSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.getProgressionData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.init (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.isActive (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.isAvailable (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.isEnabled (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.isMapVisited (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.isMapboxMode (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.onDisconnected (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.onLobbyInited (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.removeProgressionListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.showSurvey (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxController.storeCycle (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController — DECLARES_PROPERTY → gui.game_control.mapbox_controller.MapboxController.surveyManager (Runtime property descriptor)
- gui.game_control.mapbox_controller.MapboxController — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxController — INHERITS → skeletons.gui.game_control.IMapboxController (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxProgressionCtx — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionCtx.getRequestType (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionCtx — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionCtx — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionCtx.isCaching (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionCtx — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionCtx.isClanSyncRequired (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__getProgressionRestartTimeWithRandomDelay (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__onSyncCompleted (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__request (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__timerUpdate (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider.fini (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider.forceUpdateProgressData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getProgressionData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getProgressionRestartTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getRestartTimer (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getTimer (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider.init (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider.start (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxProgressionDataProvider.stop (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxSettingsManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSettingsManager.addVisitedMap (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSettingsManager.clearSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSettingsManager.getPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSettingsManager.isMapVisited (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSettingsManager.setPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSettingsManager.start (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSettingsManager.stop (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSettingsManager.storeCycle (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__clearSavedAnswers (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__findQuestionToShow (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__isShownAllQuestions (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__processLinkedAnswers (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.canContinue (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.clearSurvey (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.fini (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.getCurrentQuestionIdx (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.getMapId (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.getNextQuestion (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.getPreviousQuestion (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.getQuestion (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.getSelectedAnswers (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.getSurveyData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.getSurveyGroup (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.getTotalQuestionsCount (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.resetSurvey (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.saveAnswers (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — DECLARES_METHOD → gui.game_control.mapbox_controller.MapboxSurveyManager.startSurvey (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.Notifiable — DECLARES_METHOD → gui.game_control.mapbox_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.mapbox_controller.Notifiable — DECLARES_METHOD → gui.game_control.mapbox_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.mapbox_controller.Notifiable — DECLARES_METHOD → gui.game_control.mapbox_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.mapbox_controller.Notifiable — DECLARES_METHOD → gui.game_control.mapbox_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.mapbox_controller.Notifiable — DECLARES_METHOD → gui.game_control.mapbox_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.mapbox_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.mapbox_controller.ProgressionData — DECLARES_METHOD → gui.game_control.mapbox_controller.ProgressionData._asdict (Runtime class dictionary)
- gui.game_control.mapbox_controller.ProgressionData — DECLARES_METHOD → gui.game_control.mapbox_controller.ProgressionData._make (Runtime class dictionary)
- gui.game_control.mapbox_controller.ProgressionData — DECLARES_METHOD → gui.game_control.mapbox_controller.ProgressionData._replace (Runtime class dictionary)
- gui.game_control.mapbox_controller.ProgressionData — DECLARES_PROPERTY → gui.game_control.mapbox_controller.ProgressionData.minRank (Runtime property descriptor)
- gui.game_control.mapbox_controller.ProgressionData — DECLARES_PROPERTY → gui.game_control.mapbox_controller.ProgressionData.nextSubstage (Runtime property descriptor)
- gui.game_control.mapbox_controller.ProgressionData — DECLARES_PROPERTY → gui.game_control.mapbox_controller.ProgressionData.rewards (Runtime property descriptor)
- gui.game_control.mapbox_controller.ProgressionData — DECLARES_PROPERTY → gui.game_control.mapbox_controller.ProgressionData.surveys (Runtime property descriptor)
- gui.game_control.mapbox_controller.ProgressionData — DECLARES_PROPERTY → gui.game_control.mapbox_controller.ProgressionData.totalBattles (Runtime property descriptor)
- gui.game_control.mapbox_controller.ProgressionData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.mapbox_controller.QUESTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.RewardData — DECLARES_METHOD → gui.game_control.mapbox_controller.RewardData._asdict (Runtime class dictionary)
- gui.game_control.mapbox_controller.RewardData — DECLARES_METHOD → gui.game_control.mapbox_controller.RewardData._make (Runtime class dictionary)
- gui.game_control.mapbox_controller.RewardData — DECLARES_METHOD → gui.game_control.mapbox_controller.RewardData._replace (Runtime class dictionary)
- gui.game_control.mapbox_controller.RewardData — DECLARES_PROPERTY → gui.game_control.mapbox_controller.RewardData.bonusList (Runtime property descriptor)
- gui.game_control.mapbox_controller.RewardData — DECLARES_PROPERTY → gui.game_control.mapbox_controller.RewardData.status (Runtime property descriptor)
- gui.game_control.mapbox_controller.RewardData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.mapbox_controller.SELECTOR_BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.mapbox_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.mapbox_controller.SimpleNotifier — DECLARES_METHOD → gui.game_control.mapbox_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.mapbox_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.mapbox_controller.TimerNotifier — DECLARES_METHOD → gui.game_control.mapbox_controller.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.mapbox_controller.TimerNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.mapbox_controller.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.mapbox_controller.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.mapbox_controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.mapbox_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → adisp (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → gui.mapbox.mapbox_helpers (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → gui.server_events.caches (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → helpers.server_settings (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → random (Runtime module namespace reference)
- gui.game_control.mapbox_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:49Z | runtime_introspection | Read-only REPL inventory: 406 symbols and 409 relationships.
