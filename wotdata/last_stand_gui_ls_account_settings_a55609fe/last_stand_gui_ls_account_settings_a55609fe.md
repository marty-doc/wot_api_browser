# last_stand.gui.ls_account_settings runtime API

- Module: last_stand.gui.ls_account_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:22Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### last_stand.gui.ls_account_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "AccountSettingsKeys", 
    "AmmoPanelSwitchPreset", 
    "CURRENT_REALM", 
    "Configs", 
    "DifficultyLevel", 
    "absolute_import", 
    "clearNewStatusUnlockLevel", 
    "deepcopy", 
    "getFirstNewStatusUnlockLevel", 
    "getSettings", 
    "isSoundPlayed", 
    "setAwardUnlockedLevel", 
    "setChatFirstSeen", 
    "setNewStatusUnlockLevel", 
    "setSettings", 
    "setSoundPlayed", 
    "viewitems"
  ]
}

### last_stand.gui.ls_account_settings.AccountSettings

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

### last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

### last_stand.gui.ls_account_settings.AccountSettingsKeys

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

### last_stand.gui.ls_account_settings.AmmoPanelSwitchPreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PRESET_1", 
    "PRESET_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.ls_account_settings.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.ls_account_settings.Configs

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

### last_stand.gui.ls_account_settings.DifficultyLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.ls_account_settings.clearNewStatusUnlockLevel

- Kind: function
- Signature: (level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.ls_account_settings.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.ls_account_settings.getFirstNewStatusUnlockLevel

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.ls_account_settings.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.ls_account_settings.isSoundPlayed

- Kind: function
- Signature: (name, difficultyLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.ls_account_settings.setAwardUnlockedLevel

- Kind: function
- Signature: (level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.ls_account_settings.setChatFirstSeen

- Kind: function
- Signature: (key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.ls_account_settings.setNewStatusUnlockLevel

- Kind: function
- Signature: (level, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.ls_account_settings.setSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.ls_account_settings.setSoundPlayed

- Kind: function
- Signature: (name, difficultyLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.ls_account_settings.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- last_stand.gui.ls_account_settings.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings._getValue (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings._readSection (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings._readUserSection (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings._setValue (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.clearCache (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.convert (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getCounters (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getFavorites (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getFilter (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getManualData (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getNotifications (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.rebindKey (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setCounters (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setFavorites (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setFilter (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setManualData (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setNotifications (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — DECLARES_METHOD → last_stand.gui.ls_account_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.ls_account_settings.AmmoPanelSwitchPreset — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.ls_account_settings.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.ls_account_settings.DifficultyLevel — INHERITS → enum.IntEnum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:22Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 60 relationships.
