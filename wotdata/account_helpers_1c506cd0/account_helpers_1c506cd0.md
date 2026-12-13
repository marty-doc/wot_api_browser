# account_helpers runtime API

- Module: account_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:01Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### account_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "AccountSettings", 
    "AccountSyncData", 
    "BattleResultsCache", 
    "BigWorld", 
    "ClientBattleRoyale", 
    "ClientGoodies", 
    "ClientInvitations", 
    "CrewAccountController", 
    "CustomFilesCache", 
    "DossierCache", 
    "Inventory", 
    "QuestProgress", 
    "Shop", 
    "Stats", 
    "SyncController", 
    "abilities", 
    "absolute_import", 
    "account_validator", 
    "achievements20", 
    "battle_pass", 
    "challenges", 
    "client_anonymizer", 
    "client_badges", 
    "client_blueprints", 
    "client_epic_meta_game", 
    "client_ranked", 
    "client_recycle_bin", 
    "convertGold", 
    "counter_settings", 
    "datetime", 
    "dog_tags", 
    "festivity_manager", 
    "game_restrictions", 
    "gameplay_ctx", 
    "getAccountDatabaseID", 
    "getAccountHelpersConfig", 
    "getPlayerID", 
    "getPremiumExpiryDelta", 
    "gift_system", 
    "isClanEnabled", 
    "isDemonstrator", 
    "isDemonstratorExpert", 
    "isLongDisconnectedFromCenter", 
    "isMoneyTransfer", 
    "isOutOfWallet", 
    "isRoamingEnabled", 
    "maps_training", 
    "offers", 
    "optional_devices_assistant_config", 
    "persistent_caches", 
    "pet_system", 
    "premium_info", 
    "rare_achievements", 
    "session_statistics", 
    "settings_core", 
    "spa_flags", 
    "telecom_rentals", 
    "tokens", 
    "trade_in", 
    "vehicle_rotation", 
    "winback"
  ]
}

### account_helpers.ACCOUNT_ATTR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

### account_helpers.AccountSettings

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

### account_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSettings"
}

### account_helpers.convertGold

- Kind: function
- Signature: (gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.getAccountDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.getAccountHelpersConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.getPlayerID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.getPremiumExpiryDelta

- Kind: function
- Signature: (expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.isClanEnabled

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.isDemonstrator

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.isDemonstratorExpert

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.isLongDisconnectedFromCenter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.isMoneyTransfer

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.isOutOfWallet

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.isRoamingEnabled

- Kind: function
- Signature: (attrs)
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

- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings._getValue (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings._readSection (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings._setValue (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.clearCache (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.convert (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getCounters (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getFilter (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getManualData (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getSettings (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setCounters (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setFilter (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setManualData (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setSettings (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- account_helpers.AccountSettings — DECLARES_METHOD → account_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- account_helpers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.AccountSyncData (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.ClientBattleRoyale (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.ClientGoodies (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.CrewAccountController (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.CustomFilesCache (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.DossierCache (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.Inventory (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.QuestProgress (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.Shop (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.Stats (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.SyncController (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.abilities (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.account_validator (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.achievements20 (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.battle_pass (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.challenges (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.client_anonymizer (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.client_badges (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.client_blueprints (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.client_epic_meta_game (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.client_ranked (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.client_recycle_bin (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.counter_settings (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.dog_tags (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.festivity_manager (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.game_restrictions (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.gameplay_ctx (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.gift_system (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.maps_training (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.offers (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.optional_devices_assistant_config (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.persistent_caches (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.pet_system (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.premium_info (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.rare_achievements (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.session_statistics (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.settings_core (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.spa_flags (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.telecom_rentals (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.tokens (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.trade_in (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.vehicle_rotation (Runtime module namespace reference)
- account_helpers — IMPORTS → account_helpers.winback (Runtime module namespace reference)
- account_helpers — IMPORTS → datetime (Runtime module namespace reference)
- account_helpers — IMPORTS → shared_utils.account_helpers.BattleResultsCache (Runtime module namespace reference)
- account_helpers — IMPORTS → shared_utils.account_helpers.ClientInvitations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:01Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 103 relationships.
