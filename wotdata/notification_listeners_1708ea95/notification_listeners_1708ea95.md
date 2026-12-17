# notification.listeners runtime API

- Module: notification.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:37Z
- Symbols: 1357
- Resources: 0

## Runtime symbols

### notification.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 246, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AUCTION_FINISH_EVENT_TYPE", 
    "AUCTION_FINISH_STAGE_SEEN", 
    "AUCTION_STAGE_START_SEEN", 
    "AUCTION_START_EVENT_TYPE", 
    "AUTO_MAINTENANCE_RESULT", 
    "AccountSettings", 
    "BaseExchangeRateWithDiscountsListener", 
    "BaseReminderListener", 
    "BattleMatters", 
    "BattleMattersReminderDecorator", 
    "BattleMattersTaskReminderListener", 
    "BattlePassListener", 
    "BattlePassLockButtonDecorator", 
    "BattlePassSwitchChapterReminder", 
    "BattlePassSwitchChapterReminderDecorator", 
    "C11nMessageDecorator", 
    "C11nProgressiveItemDecorator", 
    "C2DProgressionStyleDecorator", 
    "CHALLENGES_REMINDER_SEEN_NOTIFICATION", 
    "CHALLENGES_START_SEEN_NOTIFICATION", 
    "CLANS", 
    "CLAN_APPLICATION_STATES", 
    "COLLECTIONS_RENEW_EVENT_TYPE", 
    "COLLECTIONS_UPDATED_ENTRY_EVENT_TYPE", 
    "COLLECTION_START_EVENT_TYPE", 
    "ChallengesListener", 
    "ChallengesReminderDecorator", 
    "ChallengesStartDecorator", 
    "ClanAppActionDecorator", 
    "ClanAppsDecorator", 
    "ClanInvitesActionDecorator", 
    "ClanInvitesDecorator", 
    "ClanListener", 
    "ClanSingleAppDecorator", 
    "ClanSingleInviteDecorator", 
    "CoinsNotificationLogger", 
    "CollectionCustomMessageDecorator", 
    "CollectionsListener", 
    "CollectionsLockButtonDecorator", 
    "CollectorVehicleConsts", 
    "Configs", 
    "DAILY_QUESTS_CONFIG", 
    "DOG_TAGS_CONFIG", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "EasyTankEquipStateListener", 
    "EmailConfirmationReminderListener", 
    "EmailConfirmationReminderMessageDecorator", 
    "EventsHandler", 
    "ExchangeRateDiscountDecorator", 
    "ExchangeRateShowFormat", 
    "FreeXPVehicleObtainedDecorator", 
    "FreeXpReserveSwitcherListener", 
    "FreeXpVehicleListener", 
    "FriendshipRequestDecorator", 
    "FriendshipRqsListener", 
    "GFNotificationTemplates", 
    "GetClanInfoCtx", 
    "GoldExchangeRatesDiscountsListener", 
    "IAppLoader", 
    "IBattleMattersController", 
    "IBattlePassController", 
    "IChallengesController", 
    "ICollectionsSystemController", 
    "IEasyTankEquipController", 
    "IEventsCache", 
    "IEventsNotificationsController", 
    "IExchangeRatesWithDiscountsProvider", 
    "IGameSessionController", 
    "IGlobalListener", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "ILoginManager", 
    "ILootBoxSystemController", 
    "INTEGRATED_AUCTION_NOTIFICATIONS", 
    "INotificationWindowController", 
    "IS_BATTLE_PASS_EXTRA_START_NOTIFICATION_SEEN", 
    "IS_BATTLE_PASS_START_NOTIFICATION_SEEN", 
    "ISeniorityAwardsController", 
    "ISettingsCache", 
    "ISteamCompletionController", 
    "IWGNPSteamAccRequestController", 
    "IWinbackController", 
    "IntegratedAuctionListener", 
    "IntegratedAuctionStageFinishDecorator", 
    "IntegratedAuctionStageStartDecorator", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOOT_BOXES_WAS_FINISHED", 
    "LOOT_BOXES_WAS_STARTED", 
    "LUI_RULES", 
    "LockButtonMessageDecorator", 
    "LootBoxSystemDecorator", 
    "LootBoxSystemListener", 
    "LowPriorityDecorator", 
    "MAPS_TRAINING_ENABLED_KEY", 
    "MAX_GRADE_ID", 
    "MapboxButtonDecorator", 
    "MessageDecorator", 
    "MessengerEntry", 
    "MissingEventsDecorator", 
    "MissingEventsListener", 
    "NDQSwitcherListener", 
    "NOTIFICATION_TYPE", 
    "NotificationData", 
    "NotificationPathPart", 
    "NotificationPriorityLevel", 
    "NotificationsListeners", 
    "OWNS_FREE_XP_VEHICLE_NOTIFICATION", 
    "PERSONAL_EXCHANGE_RATES", 
    "PLAYER_SUBSCRIPTIONS_CONFIG", 
    "PM3NotificationListener", 
    "PM3QuestDecorator", 
    "PM4QuestDecorator", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "PROGRESSIVE_REWARD_VISITED", 
    "PROTO_TYPE", 
    "PetSystemDecorator", 
    "PostProgressionDecorator", 
    "PrbInviteDecorator", 
    "PrbInvitesListener", 
    "PremiumConfigs", 
    "PrestigeFirstEntryDecorator", 
    "PrestigeListener", 
    "PrestigeLvlUpDecorator", 
    "ProgressiveRewardDecorator", 
    "ProgressiveRewardListener", 
    "R", 
    "RECRUITS_NOTIFICATIONS", 
    "RecertificationFormStateListener", 
    "RecruitReminderListener", 
    "RecruitReminderMessageDecorator", 
    "RewardNotificationLogger", 
    "SCH_CLIENT_MSG_TYPE", 
    "SENIORITY_AWARDS_COINS_REMINDER_SHOWN_TIMESTAMP", 
    "SERVER_CMD_BP_EXTRA_FINISH", 
    "SERVER_CMD_BP_EXTRA_WILL_END_SOON", 
    "SERVER_CMD_BP_GAMEMODE_ENABBLED", 
    "SM_TYPE", 
    "SYNC_KEYS", 
    "SYSTEM_MESSAGES", 
    "SYS_MESSAGE_TYPE", 
    "SeniorityAwardsDecorator", 
    "SeniorityAwardsLogSpaces", 
    "SeniorityAwardsManualClaimListener", 
    "SeniorityAwardsStateListener", 
    "SeniorityAwardsStorageKeys", 
    "SeniorityAwardsTokenListener", 
    "SeniorityAwardsVehicleSelectionListener", 
    "ServiceChannelListener", 
    "SimpleNotifier", 
    "SkillTreePerkAvailableListener", 
    "StatusTypes", 
    "SwitchState", 
    "SwitcherListener", 
    "SystemMessages", 
    "TYPE_CHECKING", 
    "TankPremiumListener", 
    "TimeFormatter", 
    "USER_ACTION_ID", 
    "UpgradeTrophyDeviceListener", 
    "UsersInfoHelper", 
    "VEH_SKILL_TREE_POPUP_SHOWN", 
    "VEH_SKILL_TREE_RECORDED_NOFITICATION_NODE", 
    "VIEW_ALIAS", 
    "VehSkillTreePerkAvailableDecorator", 
    "VehiclePostProgressionUnlockListener", 
    "VehicleSelectionNotificationLogger", 
    "ViewKey", 
    "WDR_CURRENCY", 
    "WGNCPopUpDecorator", 
    "WGNC_DATA_PROXY_TYPE", 
    "WinbackSelectableRewardReminder", 
    "WinbackSelectableRewardReminderDecorator", 
    "XMPP_ITEM_TYPE", 
    "XpTranslationRatesDiscountsListener", 
    "_ClanAppsListener", 
    "_ClanNotificationsCommonListener", 
    "_ClanPersonalInvitesListener", 
    "_FEATURES_DATA", 
    "_FUNCTION", 
    "_FeatureState", 
    "_NotificationListener", 
    "_StateExtractor", 
    "_WGNCListener", 
    "_WGNCListenersContainer", 
    "_WGNCNotificationListener", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "collectAllNotificationsListeners", 
    "defaultdict", 
    "dependency", 
    "events", 
    "findActiveWindow", 
    "first", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_wgncEvents", 
    "g_wgncProvider", 
    "getAllRecruitsInfo", 
    "getCache", 
    "getCheapestAvailablePerk", 
    "getFreeXpEarningVehicles", 
    "getIsStartFinishNotificationsVisible", 
    "getTextResource", 
    "getTimestampByStrDate", 
    "i18n", 
    "isCollectionRenewSeen", 
    "isCollectionStartedSeen", 
    "isCollectionsUpdatedEntrySeen", 
    "isFirstEntryNotificationShown", 
    "isInClanEnterCooldown", 
    "isSeniorityAwardsSystemNotificationShowed", 
    "itertools", 
    "json", 
    "logging", 
    "mapGradeIDToUI", 
    "partial", 
    "prbInvitesProperty", 
    "proto_getter", 
    "range", 
    "registerNotificationsListeners", 
    "serverSettingsChangeListener", 
    "setCollectionStartedSeen", 
    "setFirstEntryNotificationShown", 
    "setSeniorityAwardEventStateSetting", 
    "showInvitationInWindowsBar", 
    "text_styles", 
    "time", 
    "time_utils", 
    "uuid", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "weeklyQuestsSchema", 
    "wg_async", 
    "wg_await", 
    "wgnc_settings"
  ]
}

### notification.listeners.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### notification.listeners.AUCTION_FINISH_EVENT_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.AUCTION_FINISH_STAGE_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.AUCTION_STAGE_START_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.AUCTION_START_EVENT_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.AUTO_MAINTENANCE_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BUY_NOT_AUTO_EQUIP", 
    "DISABLED_OPTION", 
    "NOT_ENOUGH_ASSETS", 
    "NOT_PERFORMED", 
    "OK", 
    "RENT_IS_ALMOST_OVER", 
    "RENT_IS_OVER"
  ], 
  "bases": []
}

### notification.listeners.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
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

### notification.listeners.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "key", 
      "command", 
      "commandSectionItems"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ds", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "name", 
      "value", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "expectedCommand", 
      "expectedKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "newCommand", 
      "commandKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "oldCommand", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "value", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehIntCD", 
      "modules"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defaultDict", 
      "savedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BaseExchangeRateWithDiscountsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BaseExchangeRateWithDiscountsListener__ENTITY_ID", 
    "_BaseExchangeRateWithDiscountsListener__NOTIFICATION_FORMAT_MAPPING", 
    "_BaseExchangeRateWithDiscountsListener__PRIORITY_LEVEL", 
    "_BaseExchangeRateWithDiscountsListener__TEMPLATE", 
    "_BaseExchangeRateWithDiscountsListener__discountEndTime", 
    "_BaseExchangeRateWithDiscountsListener__discountInformation", 
    "_BaseExchangeRateWithDiscountsListener__discountShowFormat", 
    "_BaseExchangeRateWithDiscountsListener__exchangeRatesProvider", 
    "_BaseExchangeRateWithDiscountsListener__tryNotify", 
    "_EXCHANGE_TYPE", 
    "_TYPE", 
    "_createDecorator", 
    "_createNotificationData", 
    "_discountPercent", 
    "_discountTypeName", 
    "_exchangeRate", 
    "_onUpdate", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__discountEndTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener"
}

### notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__discountInformation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener"
}

### notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__discountShowFormat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener"
}

### notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BaseExchangeRateWithDiscountsListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BaseExchangeRateWithDiscountsListener._createNotificationData

- Kind: method
- Signature: (self, priority, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "priority"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.BaseExchangeRateWithDiscountsListener._discountPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener"
}

### notification.listeners.BaseExchangeRateWithDiscountsListener._discountTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener"
}

### notification.listeners.BaseExchangeRateWithDiscountsListener._exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener"
}

### notification.listeners.BaseExchangeRateWithDiscountsListener._onUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BaseExchangeRateWithDiscountsListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BaseExchangeRateWithDiscountsListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseExchangeRateWithDiscountsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BaseReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_cmpNotifications", 
    "_createDecorator", 
    "_createNotificationData", 
    "_getNotificationId", 
    "_getNotificationType", 
    "_notify", 
    "_notifyOrRemove", 
    "_removeNotification"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.BaseReminderListener._cmpNotifications

- Kind: method
- Signature: (self, new, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "new", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BaseReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BaseReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.BaseReminderListener._getNotificationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BaseReminderListener._getNotificationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BaseReminderListener._notify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStateChanged"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.BaseReminderListener._notifyOrRemove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isAdding", 
      "isStateChanged"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.BaseReminderListener._removeNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMatters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLES_COUNT_WITHOUT_PROGRESS", 
    "BATTLE_MATTERS_SETTINGS", 
    "LAST_BATTLE_TIME", 
    "LAST_QUEST_PROGRESS", 
    "QUEST_IDX_FOR_LAST_UPDATED_PROGRESS", 
    "REMINDER_LAST_DISPLAY_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.BattleMattersReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BattleMattersReminderDecorator__battleMattersController", 
    "_BattleMattersReminderDecorator__onStateChanged", 
    "_BattleMattersReminderDecorator__update", 
    "_BattleMattersReminderDecorator__updateEntityButtons", 
    "_getButtonState", 
    "_getEvents", 
    "_make", 
    "_subscribe", 
    "_unsubscribe", 
    "clear", 
    "decrementCounterOnHidden", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__onStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator._getButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersReminderDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_BattleMattersTaskReminderListener__BATTLES_WITHOUT_PROGRESS_PERIOD", 
    "_BattleMattersTaskReminderListener__ENTITY_ID", 
    "_BattleMattersTaskReminderListener__TEMPLATE", 
    "_BattleMattersTaskReminderListener__TYPE", 
    "_BattleMattersTaskReminderListener__bmCtrl", 
    "_BattleMattersTaskReminderListener__gameSession", 
    "_BattleMattersTaskReminderListener__isLongTimeWithoutProgress", 
    "_BattleMattersTaskReminderListener__isShowedToday", 
    "_BattleMattersTaskReminderListener__isToday", 
    "_BattleMattersTaskReminderListener__onBackFromBattle", 
    "_BattleMattersTaskReminderListener__onProgressReset", 
    "_BattleMattersTaskReminderListener__onStateChanged", 
    "_BattleMattersTaskReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "_getEvents", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

### notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__isLongTimeWithoutProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__isShowedToday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__isToday

- Kind: method
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__onBackFromBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__onProgressReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__onStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener._createNotificationData

- Kind: method
- Signature: (self, priority, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "priority"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.BattleMattersTaskReminderListener._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattleMattersTaskReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattleMattersTaskReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_BattlePassListener__arenaBonusTypesEnabledState", 
    "_BattlePassListener__arenaBonusTypesHandlers", 
    "_BattlePassListener__battlePass", 
    "_BattlePassListener__checkAndNotify", 
    "_BattlePassListener__checkAndNotifyOtherBattleTypes", 
    "_BattlePassListener__initArenaBonusTypeEnabledStates", 
    "_BattlePassListener__isFinished", 
    "_BattlePassListener__isStarted", 
    "_BattlePassListener__itemsCache", 
    "_BattlePassListener__notificationCtrl", 
    "_BattlePassListener__notifyExtraWillEndSoon", 
    "_BattlePassListener__notifyFinishExtra", 
    "_BattlePassListener__notifyGamemodeEnabled", 
    "_BattlePassListener__notifyStartExtra", 
    "_BattlePassListener__onBattlePassSettingsChange", 
    "_BattlePassListener__onEventNotification", 
    "_BattlePassListener__onSeasonStateChange", 
    "_BattlePassListener__pushBattleRoyaleEnableChange", 
    "_BattlePassListener__pushComp7LightModeChanged", 
    "_BattlePassListener__pushComp7ModeChanged", 
    "_BattlePassListener__pushEnableChangeRanked", 
    "_BattlePassListener__pushEnableChangedForArenaBonusType", 
    "_BattlePassListener__pushEnabled", 
    "_BattlePassListener__pushEpicBattleModeChanged", 
    "_BattlePassListener__pushFinished", 
    "_BattlePassListener__pushPause", 
    "_BattlePassListener__pushStarted", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.BattlePassListener._BattlePassListener__checkAndNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldMode", 
      "newMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__checkAndNotifyOtherBattleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__initArenaBonusTypeEnabledStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__notifyExtraWillEndSoon

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__notifyFinishExtra

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__notifyGamemodeEnabled

- Kind: method
- Signature: (self, eventNotification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventNotification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__notifyStartExtra

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__onBattlePassSettingsChange

- Kind: method
- Signature: (self, newMode, oldMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newMode", 
      "oldMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__onEventNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "added", 
      "removed"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__onSeasonStateChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__pushBattleRoyaleEnableChange

- Kind: method
- Signature: (isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__pushComp7LightModeChanged

- Kind: method
- Signature: (isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__pushComp7ModeChanged

- Kind: method
- Signature: (isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__pushEnableChangeRanked

- Kind: method
- Signature: (isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__pushEnableChangedForArenaBonusType

- Kind: method
- Signature: (self, arenaBonusType, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaBonusType", 
      "newValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__pushEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__pushEpicBattleModeChanged

- Kind: method
- Signature: (isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__pushFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__pushPause

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1697, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener._BattlePassListener__pushStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassLockButtonDecorator__battlePassController", 
    "_BattlePassLockButtonDecorator__update", 
    "_BattlePassLockButtonDecorator__updateEntityButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1219, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassLockButtonDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattlePassSwitchChapterReminder__ENTITY_ID", 
    "_BattlePassSwitchChapterReminder__addListeners", 
    "_BattlePassSwitchChapterReminder__battlePassController", 
    "_BattlePassSwitchChapterReminder__removeListeners", 
    "_BattlePassSwitchChapterReminder__tryNotify", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### notification.listeners.BattlePassSwitchChapterReminder._BattlePassSwitchChapterReminder__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminder._BattlePassSwitchChapterReminder__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminder._BattlePassSwitchChapterReminder__tryNotify

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1864, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminder._createDecorator

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminder.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminder.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassSwitchChapterReminderDecorator__makeEntity", 
    "_BattlePassSwitchChapterReminderDecorator__makeSettings", 
    "getGroup", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeEntity

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminderDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.BattlePassSwitchChapterReminderDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.BattlePassSwitchChapterReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.C11nMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_changeHangarSpace", 
    "_getIsLocked", 
    "_getLockAliases", 
    "_getVehicle", 
    "_onDequeued", 
    "_updateButtons", 
    "clear", 
    "itemsCache"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.listeners.C11nMessageDecorator._changeHangarSpace

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.C11nMessageDecorator._getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.C11nMessageDecorator._getLockAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.C11nMessageDecorator._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.C11nMessageDecorator._onDequeued

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.C11nMessageDecorator._updateButtons

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.C11nMessageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.C11nProgressiveItemDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_C11nProgressiveItemDecorator__setTooltip", 
    "_updateButtonsState", 
    "lockedButtonTooltip"
  ], 
  "bases": [
    "notification.decorators.C11nMessageDecorator"
  ]
}

### notification.listeners.C11nProgressiveItemDecorator._C11nProgressiveItemDecorator__setTooltip

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C11nProgressiveItemDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLocked"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.C11nProgressiveItemDecorator._updateButtonsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C11nProgressiveItemDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.C2DProgressionStyleDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getIsLocked", 
    "_getVehicle", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.C11nMessageDecorator"
  ]
}

### notification.listeners.C2DProgressionStyleDecorator._getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C2DProgressionStyleDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.C2DProgressionStyleDecorator._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C2DProgressionStyleDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.C2DProgressionStyleDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.C2DProgressionStyleDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CHALLENGES_REMINDER_SEEN_NOTIFICATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.CHALLENGES_START_SEEN_NOTIFICATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.CLANS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 510, 
  "attribute_names": [
    "CLANINVITESWINDOW_DATAUPDATED", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_LINK", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_TEXT", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOEXPIREDREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESACTUAL_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESEXPIRED_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESPROCESSED_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_INVITE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_TEXT", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOPROCESSEDREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_SERVERERROR_TEXT", 
    "CLANINVITESWINDOW_DUMMY_SERVERERROR_TITLE", 
    "CLANINVITESWINDOW_FILTERS_ACTUAL", 
    "CLANINVITESWINDOW_FILTERS_ALL", 
    "CLANINVITESWINDOW_FILTERS_EXPIRED", 
    "CLANINVITESWINDOW_FILTERS_HASANSWER", 
    "CLANINVITESWINDOW_FILTERS_PROCESSED", 
    "CLANINVITESWINDOW_HEADER_FREEPLACESINCLAN", 
    "CLANINVITESWINDOW_HEADER_INVITEINCLAN", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_INFO", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_NOPLACES", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_RECRUITEMENTSTOPPED", 
    "CLANINVITESWINDOW_STATUS_ACCEPTED", 
    "CLANINVITESWINDOW_STATUS_DAYSLEFT", 
    "CLANINVITESWINDOW_STATUS_DECLINED", 
    "CLANINVITESWINDOW_STATUS_ERROR", 
    "CLANINVITESWINDOW_STATUS_EXPIRED", 
    "CLANINVITESWINDOW_STATUS_HOURSLEFT", 
    "CLANINVITESWINDOW_STATUS_MINUTESLEFT", 
    "CLANINVITESWINDOW_STATUS_SENT", 
    "CLANINVITESWINDOW_TABINVITES", 
    "CLANINVITESWINDOW_TABLE_ACTIONS", 
    "CLANINVITESWINDOW_TABLE_INVITEBUTTON", 
    "CLANINVITESWINDOW_TABLE_SENT", 
    "CLANINVITESWINDOW_TABLE_SHOWMORE", 
    "CLANINVITESWINDOW_TABLE_STATUS", 
    "CLANINVITESWINDOW_TABLE_USERNAME", 
    "CLANINVITESWINDOW_TABREQUESTS", 
    "CLANINVITESWINDOW_TITLE", 
    "CLANINVITESWINDOW_TOOLTIPS_HEADER_INVITEBUTTON", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_BYUSER", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITEACCEPTED", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITEDECLINED", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITESENT", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_SENDER", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_DISABLED", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLED", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLEDTRYTOREFRESH", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_BYUSER", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTACCEPTED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTDECLINED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTEXPIRED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTSENT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUESTDUETOCD_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUEST_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTSENDINVITE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_INVITEBUTTON", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS_HEADER", 
    "CLANINVITE_NOTIFICATION_USERNAMEERROR", 
    "CLANLANDING_NOTIFICATION_ARCHIVED", 
    "CLANLANDING_NOTIFICATION_COMMONERROR", 
    "CLANLANDING_NOTIFICATION_DELETED", 
    "CLANLANDING_NOTIFICATION_EDITED", 
    "CLANLANDING_NOTIFICATION_LENGTHEXCEEDED", 
    "CLANLANDING_NOTIFICATION_LIMITREACHED", 
    "CLANLANDING_NOTIFICATION_NOPERMISSION", 
    "CLANLANDING_NOTIFICATION_NOTEXIST", 
    "CLANLANDING_NOTIFICATION_RULESVIOLATED", 
    "CLANPERSONALINVITESWINDOW_ACTUALINVITES", 
    "CLANPERSONALINVITESWINDOW_DECLINESELECTED", 
    "CLANPERSONALINVITESWINDOW_HEADERTEXT", 
    "CLANPERSONALINVITESWINDOW_LOADING", 
    "CLANPERSONALINVITESWINDOW_NOINVITES", 
    "CLANPERSONALINVITESWINDOW_SELECTALL", 
    "CLANPERSONALINVITESWINDOW_TABLE_ACTIONS", 
    "CLANPERSONALINVITESWINDOW_TABLE_CLANNAME", 
    "CLANPERSONALINVITESWINDOW_TABLE_STATUS", 
    "CLANPERSONALINVITESWINDOW_TITLE", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_DISABLED", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLED", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUESTDUETOCD_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_RATING", 
    "CLANPERSONALINVITESWI

### notification.listeners.CLANS.clanprofile_summaryview_blocklbl

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CLANS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CLANS.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CLANS.clanprofile_summaryview_statusmsg

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CLANS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CLANS.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CLANS.globalmapview_statistics10

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CLANS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CLANS.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CLANS.globalmapview_statistics6

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CLANS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CLANS.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CLANS.globalmapview_statistics8

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CLANS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CLANS.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CLAN_APPLICATION_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### notification.listeners.COLLECTIONS_RENEW_EVENT_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.COLLECTIONS_UPDATED_ENTRY_EVENT_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.COLLECTION_START_EVENT_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.ChallengesListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChallengesListener__DEFAULT_ENTITY_ID", 
    "_ChallengesListener__TEMPLATE", 
    "_ChallengesListener__TYPE", 
    "_ChallengesListener__challenges", 
    "_ChallengesListener__hasReminderNotification", 
    "_ChallengesListener__pushNotification", 
    "_ChallengesListener__pushReminderNotification", 
    "_ChallengesListener__pushStartNotification", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.ChallengesListener._ChallengesListener__hasReminderNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesListener._ChallengesListener__pushNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesListener._ChallengesListener__pushReminderNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesListener._ChallengesListener__pushStartNotification

- Kind: method
- Signature: (self, entityId, firstNotification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityId", 
      "firstNotification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ENTITY_ID", 
    "_ChallengesReminderDecorator__challenges", 
    "_ChallengesReminderDecorator__makeEntity", 
    "_ChallengesReminderDecorator__makeSettings", 
    "_ChallengesReminderDecorator__update", 
    "_ChallengesReminderDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getSavedData", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1861, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesReminderDecorator._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesReminderDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesReminderDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesStartDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChallengesStartDecorator__challenges", 
    "_ChallengesStartDecorator__updateEntityButtons", 
    "_getButtonState", 
    "_make", 
    "decrementCounterOnHidden", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.ChallengesStartDecorator._ChallengesStartDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesStartDecorator._getButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesStartDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesStartDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesStartDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesStartDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesStartDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ChallengesStartDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanAppActionDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getName", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._ClassBaseActionDecorator"
  ]
}

### notification.listeners.ClanAppActionDecorator._getName

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanAppActionDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanAppActionDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanAppActionDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanAppsDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getFormatter", 
    "_getTemplateId", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._ClanMultiDecorator"
  ]
}

### notification.listeners.ClanAppsDecorator._getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanAppsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanAppsDecorator._getTemplateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanAppsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanAppsDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanAppsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanInvitesActionDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getName", 
    "getType", 
    "setUserName", 
    "update"
  ], 
  "bases": [
    "notification.decorators._ClassBaseActionDecorator"
  ]
}

### notification.listeners.ClanInvitesActionDecorator._getName

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanInvitesActionDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanInvitesActionDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanInvitesActionDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanInvitesActionDecorator.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanInvitesActionDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanInvitesActionDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanInvitesActionDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanInvitesDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getFormatter", 
    "_getTemplateId", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._ClanMultiDecorator"
  ]
}

### notification.listeners.ClanInvitesDecorator._getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanInvitesDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanInvitesDecorator._getTemplateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanInvitesDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanInvitesDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanInvitesDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "settingsCore", 
    "startClanListening", 
    "stopClanListening", 
    "webCtrl"
  ], 
  "bases": [
    "gui.clans.interfaces.IClanListener"
  ]
}

### notification.listeners.ClanListener.startClanListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanListener.stopClanListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getButtonsStates", 
    "_getDefState", 
    "_getFormatter", 
    "_getTemplateId", 
    "_getText", 
    "getAccountID", 
    "getApplicationID", 
    "getType", 
    "getUserName", 
    "setClanEnterCooldown", 
    "setUserName"
  ], 
  "bases": [
    "notification.decorators._ClanSingleDecorator"
  ]
}

### notification.listeners.ClanSingleAppDecorator._getButtonsStates

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator._getDefState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator._getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator._getTemplateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator._getText

- Kind: method
- Signature: (self, formatter, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatter", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator.getAccountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator.getApplicationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator.setClanEnterCooldown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleAppDecorator.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleInviteDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ClanSingleInviteDecorator__isInClanEnterCooldown", 
    "_getButtonsStates", 
    "_getDefState", 
    "_getFormatter", 
    "_getTemplateId", 
    "_getText", 
    "getClanAbbrev", 
    "getClanID", 
    "getInviteID", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._ClanSingleDecorator"
  ]
}

### notification.listeners.ClanSingleInviteDecorator._ClanSingleInviteDecorator__isInClanEnterCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleInviteDecorator._getButtonsStates

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleInviteDecorator._getDefState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleInviteDecorator._getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleInviteDecorator._getTemplateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleInviteDecorator._getText

- Kind: method
- Signature: (self, formatter, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatter", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleInviteDecorator.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleInviteDecorator.getClanID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleInviteDecorator.getInviteID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ClanSingleInviteDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CoinsNotificationLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

### notification.listeners.CoinsNotificationLogger.handleClickAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CoinsNotificationLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.CoinsNotificationLogger.handleDisplayedAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CoinsNotificationLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.CollectionCustomMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CollectionCustomMessageDecorator__makeEntity", 
    "_CollectionCustomMessageDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.CollectionsLockButtonDecorator"
  ]
}

### notification.listeners.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeEntity

- Kind: method
- Signature: (self, message, messageType, savedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionCustomMessageDecorator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "messageType", 
      "savedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionCustomMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionCustomMessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionCustomMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionCustomMessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionCustomMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_CollectionsListener__COLLECTION_ENTRY_ENTITY_ID", 
    "_CollectionsListener__NOTIFICATIONS", 
    "_CollectionsListener__collections", 
    "_CollectionsListener__eventNotifications", 
    "_CollectionsListener__onAvailabilityChanged", 
    "_CollectionsListener__onCollectionStartEvent", 
    "_CollectionsListener__onCollectionsEvent", 
    "_CollectionsListener__onCollectionsRenewEvent", 
    "_CollectionsListener__onCollectionsUpdatedEntryEvent", 
    "_CollectionsListener__onEventNotification", 
    "_CollectionsListener__pushCollectionsCustomMessage", 
    "_CollectionsListener__pushDisabled", 
    "_CollectionsListener__pushEnabled", 
    "_CollectionsListener__pushStarted", 
    "_CollectionsListener__tryNotify", 
    "_getEvents", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

### notification.listeners.CollectionsListener._CollectionsListener__onAvailabilityChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._CollectionsListener__onCollectionStartEvent

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._CollectionsListener__onCollectionsEvent

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._CollectionsListener__onCollectionsRenewEvent

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._CollectionsListener__onCollectionsUpdatedEntryEvent

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._CollectionsListener__onEventNotification

- Kind: method
- Signature: (self, added, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "added", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._CollectionsListener__pushCollectionsCustomMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "title", 
      "text", 
      "messageType", 
      "notificationType", 
      "entityID", 
      "savedData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._CollectionsListener__pushDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._CollectionsListener__pushEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._CollectionsListener__pushStarted

- Kind: method
- Signature: (self, collection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._CollectionsListener__tryNotify

- Kind: method
- Signature: (self, notifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notifications"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CollectionsLockButtonDecorator__collectionsSystem", 
    "_CollectionsLockButtonDecorator__update", 
    "_CollectionsLockButtonDecorator__updateEntityButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1418, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsLockButtonDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectionsLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.CollectionsLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.CollectorVehicleConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLECTOR_MEDAL_PREFIX", 
    "COLLECTOR_VEHICLES_TAG", 
    "CONFIG_NAME", 
    "IS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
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

### notification.listeners.DAILY_QUESTS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.DOG_TAGS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.EXCHANGE_RATE_FREE_XP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.EXCHANGE_RATE_GOLD_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.EasyTankEquipStateListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EasyTankEquipStateListener__checkLastState", 
    "_EasyTankEquipStateListener__easyTankEquipCtrl", 
    "_EasyTankEquipStateListener__pushPause", 
    "_EasyTankEquipStateListener__pushPauseFinished", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.EasyTankEquipStateListener._EasyTankEquipStateListener__checkLastState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EasyTankEquipStateListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EasyTankEquipStateListener._EasyTankEquipStateListener__pushPause

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EasyTankEquipStateListener", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EasyTankEquipStateListener._EasyTankEquipStateListener__pushPauseFinished

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EasyTankEquipStateListener", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EasyTankEquipStateListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EasyTankEquipStateListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2975, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EasyTankEquipStateListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EasyTankEquipStateListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EmailConfirmationReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EmailConfirmationReminderListener__ENTITY_ID", 
    "_EmailConfirmationReminderListener__removeNotify", 
    "_EmailConfirmationReminderListener__steamRegistrationCtrl", 
    "_EmailConfirmationReminderListener__tryNotify", 
    "_EmailConfirmationReminderListener__wgnpSteamAccCtrl", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### notification.listeners.EmailConfirmationReminderListener._EmailConfirmationReminderListener__removeNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EmailConfirmationReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EmailConfirmationReminderListener._EmailConfirmationReminderListener__tryNotify

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EmailConfirmationReminderListener", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.EmailConfirmationReminderListener._createDecorator

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EmailConfirmationReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EmailConfirmationReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EmailConfirmationReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EmailConfirmationReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EmailConfirmationReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EmailConfirmationReminderMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getGroup", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.EmailConfirmationReminderMessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EmailConfirmationReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EmailConfirmationReminderMessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EmailConfirmationReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EmailConfirmationReminderMessageDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EmailConfirmationReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ExchangeRateDiscountDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.ExchangeRateDiscountDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ExchangeRateDiscountDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ExchangeRateDiscountDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ExchangeRateDiscountDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ExchangeRateDiscountDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ExchangeRateDiscountDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ExchangeRateDiscountDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ExchangeRateDiscountDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ExchangeRateDiscountDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ExchangeRateDiscountDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ExchangeRateShowFormat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COEFFICIENT", 
    "INTEGER", 
    "LIMITED", 
    "TEMPORARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### notification.listeners.FreeXPVehicleObtainedDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FreeXPVehicleObtainedDecorator__lobbyContext", 
    "_FreeXPVehicleObtainedDecorator__update", 
    "_FreeXPVehicleObtainedDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getGroup", 
    "getSavedData", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1907, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FreeXPVehicleObtainedDecorator._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FreeXPVehicleObtainedDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FreeXPVehicleObtainedDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FreeXPVehicleObtainedDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FreeXPVehicleObtainedDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FreeXpReserveSwitcherListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FreeXpReserveSwitcherListener__DISABLED_MESSAGE", 
    "_FreeXpReserveSwitcherListener__ENABLED_MESSSAGE", 
    "_FreeXpReserveSwitcherListener__FreeXP_MESSAGE", 
    "_FreeXpReserveSwitcherListener__lobbyContext", 
    "_FreeXpReserveSwitcherListener__onServerSettingsChange", 
    "proto", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.FreeXpReserveSwitcherListener._FreeXpReserveSwitcherListener__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXpReserveSwitcherListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FreeXpReserveSwitcherListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXpReserveSwitcherListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FreeXpReserveSwitcherListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXpReserveSwitcherListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FreeXpVehicleListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FreeXpVehicleListener__DEFAULT_ENTITY_ID", 
    "_FreeXpVehicleListener__TEMPLATE", 
    "_FreeXpVehicleListener__TYPE", 
    "_FreeXpVehicleListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.FreeXpVehicleListener._FreeXpVehicleListener__tryNotify

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXpVehicleListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3467, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.FreeXpVehicleListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXpVehicleListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FreeXpVehicleListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FreeXpVehicleListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRequestDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_make", 
    "_receivedAt", 
    "getGroup", 
    "getOrder", 
    "getType", 
    "proto", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.listeners.FriendshipRequestDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRequestDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRequestDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRequestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRequestDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRequestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRequestDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRequestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRequestDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRequestDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRqsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_FriendshipRqsListener__me_onFriendshipRequestsAdded", 
    "_FriendshipRqsListener__me_onFriendshipRequestsUpdated", 
    "_FriendshipRqsListener__me_onPluginDisconnected", 
    "_FriendshipRqsListener__me_onUserActionReceived", 
    "_FriendshipRqsListener__setRequest", 
    "_FriendshipRqsListener__updateRequest", 
    "_FriendshipRqsListener__updateRequests", 
    "proto", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onFriendshipRequestsAdded

- Kind: method
- Signature: (self, contacts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRqsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contacts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onFriendshipRequestsUpdated

- Kind: method
- Signature: (self, contacts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRqsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contacts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onPluginDisconnected

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRqsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "protoType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onUserActionReceived

- Kind: method
- Signature: (self, actionID, contact, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRqsListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRqsListener._FriendshipRqsListener__setRequest

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRqsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRqsListener._FriendshipRqsListener__updateRequest

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRqsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRqsListener._FriendshipRqsListener__updateRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRqsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRqsListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRqsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.FriendshipRqsListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.FriendshipRqsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.GFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CHALLENGES_CHALLENGE_COMPLETED_NOTIFICATION", 
    "CHALLENGES_FAIL_NOTIFICATION", 
    "CHALLENGES_MISSION_COMPLETED_NOTIFICATION", 
    "CHALLENGES_SHIELD_USED_NOTIFICATION", 
    "CHALLENGES_START_NOTIFICATION", 
    "FREE_XP_VEHICLE_OBTAINED_NOTIFICATION", 
    "SENIORITY_AWARD_MANUAL_CLAIM_NOTIFICATION", 
    "SENIORITY_AWARD_TOKENS_NOTIFICATION", 
    "SENIORITY_AWARD_VEHICLE_SELECTION_NOTIFICATION", 
    "SKILL_TREE_PERK_AVAILABLE_NOTIFICATION", 
    "TEST_GF_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### notification.listeners.GetClanInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.AccountsInfoCtx"
  ]
}

### notification.listeners.GetClanInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.GetClanInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.GetClanInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.GetClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.GetClanInfoCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.GetClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.GoldExchangeRatesDiscountsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EXCHANGE_TYPE", 
    "_TYPE", 
    "_discountTypeName"
  ], 
  "bases": [
    "notification.listeners.BaseExchangeRateWithDiscountsListener"
  ]
}

### notification.listeners.GoldExchangeRatesDiscountsListener._discountTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.GoldExchangeRatesDiscountsListener"
}

### notification.listeners.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### notification.listeners.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IBattleMattersController"
}

### notification.listeners.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IChallengesController"
}

### notification.listeners.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IChallengesController"
}

### notification.listeners.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "challengeID", 
      "isFree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IChallengesController"
}

### notification.listeners.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### notification.listeners.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ICollectionsSystemController"
}

### notification.listeners.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reverseSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "requiredCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEasyTankEquipController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.IEasyTankEquipController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEasyTankEquipController"
}

### notification.listeners.IEasyTankEquipController.getLoadoutByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEasyTankEquipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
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

### notification.listeners.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEventsCache"
}

### notification.listeners.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEventsCache"
}

### notification.listeners.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEventsCache"
}

### notification.listeners.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEventsCache"
}

### notification.listeners.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IEventsCache"
}

### notification.listeners.IEventsNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getEventsNotifications", 
    "onEventNotificationsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.IEventsNotificationsController.getEventsNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IEventsNotificationsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IExchangeRatesWithDiscountsProvider"
}

### notification.listeners.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rateType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IExchangeRatesWithDiscountsProvider"
}

### notification.listeners.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IGameSessionController"
}

### notification.listeners.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### notification.listeners.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### notification.listeners.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### notification.listeners.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IItemsCache"
}

### notification.listeners.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IItemsCache"
}

### notification.listeners.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IItemsCache"
}

### notification.listeners.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### notification.listeners.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILimitedUIController"
}

### notification.listeners.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILimitedUIController"
}

### notification.listeners.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILimitedUIController"
}

### notification.listeners.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILimitedUIController"
}

### notification.listeners.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILimitedUIController"
}

### notification.listeners.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### notification.listeners.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILobbyContext"
}

### notification.listeners.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILobbyContext"
}

### notification.listeners.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loginStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "email", 
      "password", 
      "serverName", 
      "isSocialToken2Login", 
      "rememberUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "login", 
      "token2", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "socialNetworkName", 
      "serverName", 
      "rememberUser", 
      "isRegistration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILoginManager"
}

### notification.listeners.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILoginManager"
}

### notification.listeners.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILoginManager"
}

### notification.listeners.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILootBoxSystemController"
}

### notification.listeners.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILootBoxSystemController"
}

### notification.listeners.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ILootBoxSystemController"
}

### notification.listeners.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.INTEGRATED_AUCTION_NOTIFICATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.INotificationWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.INotificationWindowController"
}

### notification.listeners.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.INotificationWindowController"
}

### notification.listeners.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fireReleased"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IS_BATTLE_PASS_EXTRA_START_NOTIFICATION_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.IS_BATTLE_PASS_START_NOTIFICATION_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.ISeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "completedQuests", 
      "regexp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISeniorityAwardsController"
}

### notification.listeners.ISettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISettingsCache"
}

### notification.listeners.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISettingsCache"
}

### notification.listeners.ISteamCompletionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.ISteamCompletionController.isAddEmailOverlayShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISteamCompletionController"
}

### notification.listeners.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISteamCompletionController"
}

### notification.listeners.ISteamCompletionController.isLockNotificationManagerNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISteamCompletionController"
}

### notification.listeners.ISteamCompletionController.isSteamAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.ISteamCompletionController"
}

### notification.listeners.ISteamCompletionController.setAddEmailOverlayShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Kind: method
- Signature: (self, isAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ISteamCompletionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAllowed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWGNPSteamAccRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addEmail", 
    "confirmEmail", 
    "emailAddedTime", 
    "getEmailStatus", 
    "statusEvents"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

### notification.listeners.IWGNPSteamAccRequestController.addEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWGNPSteamAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.IWGNPSteamAccRequestController.confirmEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWGNPSteamAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.IWGNPSteamAccRequestController.emailAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IWGNPSteamAccRequestController"
}

### notification.listeners.IWGNPSteamAccRequestController.getEmailStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWGNPSteamAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.IWGNPSteamAccRequestController.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IWGNPSteamAccRequestController"
}

### notification.listeners.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.listeners.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IWinbackController"
}

### notification.listeners.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IWinbackController"
}

### notification.listeners.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.IWinbackController"
}

### notification.listeners.IntegratedAuctionListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_IntegratedAuctionListener__EVENT_TYPE_TO_DECORATOR", 
    "_IntegratedAuctionListener__EVENT_TYPE_TO_SETTING", 
    "_IntegratedAuctionListener__TIME_TO_SHOW_SOON", 
    "_IntegratedAuctionListener__addNotification", 
    "_IntegratedAuctionListener__addNotifier", 
    "_IntegratedAuctionListener__clearNotifiers", 
    "_IntegratedAuctionListener__eventNotifications", 
    "_IntegratedAuctionListener__finishNotifiers", 
    "_IntegratedAuctionListener__getTimeToStart", 
    "_IntegratedAuctionListener__isFinishNotificationActive", 
    "_IntegratedAuctionListener__isNotificationNeeded", 
    "_IntegratedAuctionListener__onEventNotification", 
    "_IntegratedAuctionListener__onNotifierUpdate", 
    "_IntegratedAuctionListener__removeNotifier", 
    "_IntegratedAuctionListener__setNotificationShown", 
    "_IntegratedAuctionListener__startNotifiers", 
    "_IntegratedAuctionListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__addNotification

- Kind: method
- Signature: (self, data, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "eventType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__addNotifier

- Kind: method
- Signature: (self, notificationID, eventType, startDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "notificationID", 
      "eventType", 
      "startDate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__clearNotifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__getTimeToStart

- Kind: method
- Signature: (self, startDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startDate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__isFinishNotificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__isNotificationNeeded

- Kind: method
- Signature: (self, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__onEventNotification

- Kind: method
- Signature: (self, added, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "added", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__onNotifierUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__removeNotifier

- Kind: method
- Signature: (self, notificationID, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notificationID", 
      "eventType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__setNotificationShown

- Kind: method
- Signature: (self, settings, settingName, notificationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "settings", 
      "settingName", 
      "notificationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__tryNotify

- Kind: method
- Signature: (self, notifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notifications"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionStageFinishDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeEntity", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.IntegratedAuctionDecorator"
  ]
}

### notification.listeners.IntegratedAuctionStageFinishDecorator._makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionStageFinishDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionStageFinishDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionStageFinishDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionStageStartDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeEntity", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.IntegratedAuctionDecorator"
  ]
}

### notification.listeners.IntegratedAuctionStageStartDecorator._makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionStageStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.IntegratedAuctionStageStartDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.IntegratedAuctionStageStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.LOOT_BOXES_WAS_FINISHED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.LOOT_BOXES_WAS_STARTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.LockButtonMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getBtnState", 
    "_getButtonType", 
    "_getLockAliases", 
    "_make", 
    "_onDequeued", 
    "_onEqueued", 
    "_updateButtons", 
    "_updateButtonsState", 
    "_viewLoaded", 
    "clear", 
    "update"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.LockButtonMessageDecorator._getBtnState

- Kind: method
- Signature: (self, lock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LockButtonMessageDecorator._getButtonType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LockButtonMessageDecorator._getLockAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LockButtonMessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LockButtonMessageDecorator._onDequeued

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LockButtonMessageDecorator._onEqueued

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LockButtonMessageDecorator._updateButtons

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LockButtonMessageDecorator._updateButtonsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LockButtonMessageDecorator._viewLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LockButtonMessageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LockButtonMessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LootBoxSystemDecorator__lootBoxes", 
    "_LootBoxSystemDecorator__makeEntity", 
    "_LootBoxSystemDecorator__makeSettings", 
    "_LootBoxSystemDecorator__update", 
    "_LootBoxSystemDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getSavedData", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__makeEntity

- Kind: method
- Signature: (self, message, savedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "savedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemDecorator._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LootBoxSystemListener__lootBoxes", 
    "_LootBoxSystemListener__nameRes", 
    "_LootBoxSystemListener__onAvailabilityChanged", 
    "_LootBoxSystemListener__onStatusChanged", 
    "_LootBoxSystemListener__pushFinished", 
    "_LootBoxSystemListener__pushLootBoxesDisabled", 
    "_LootBoxSystemListener__pushLootBoxesEnabled", 
    "_LootBoxSystemListener__pushStarted", 
    "_LootBoxSystemListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.LootBoxSystemListener._LootBoxSystemListener__onAvailabilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemListener._LootBoxSystemListener__onStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushFinished

- Kind: method
- Signature: (self, eventName, boxesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "boxesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushLootBoxesDisabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushLootBoxesEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushStarted

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemListener._LootBoxSystemListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LootBoxSystemListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.LootBoxSystemListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.LowPriorityDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.MAPS_TRAINING_ENABLED_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.MAX_GRADE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### notification.listeners.MapboxButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_MapboxButtonDecorator__mapboxCtrl", 
    "_MapboxButtonDecorator__update", 
    "_MapboxButtonDecorator__updateButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.MapboxButtonDecorator._MapboxButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MapboxButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1259, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.MapboxButtonDecorator._MapboxButtonDecorator__updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MapboxButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MapboxButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MapboxButtonDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MapboxButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MapboxButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.listeners.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MissingEventsDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ENTITY_ID", 
    "_make", 
    "decrementCounterOnHidden", 
    "getGroup", 
    "getType", 
    "isPinned", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.listeners.MissingEventsDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MissingEventsDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MissingEventsDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MissingEventsDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MissingEventsDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MissingEventsDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MissingEventsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_MissingEventsListener__notificationMgr", 
    "_MissingEventsListener__onQueueUpdated", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.MissingEventsListener._MissingEventsListener__onQueueUpdated

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MissingEventsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MissingEventsListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MissingEventsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.MissingEventsListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.MissingEventsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.NDQSwitcherListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_NDQSwitcherListener__lobbyContext", 
    "_NDQSwitcherListener__onServerSettingsChange", 
    "slots", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.NDQSwitcherListener._NDQSwitcherListener__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.NDQSwitcherListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.NDQSwitcherListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.NDQSwitcherListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.NDQSwitcherListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.NDQSwitcherListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "LOOTBOX_SYSTEM_START", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.NotificationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

NotificationData(entityID, savedData, priorityLevel, entity)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entity", 
    "entityID", 
    "priorityLevel", 
    "savedData"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### notification.listeners.NotificationData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.NotificationData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.NotificationData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new NotificationData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "notification.listeners.NotificationData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.NotificationData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new NotificationData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "notification.listeners.NotificationData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.NotificationData.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.NotificationData"
}

### notification.listeners.NotificationData.entityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.NotificationData"
}

### notification.listeners.NotificationData.priorityLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.NotificationData"
}

### notification.listeners.NotificationData.savedData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.NotificationData"
}

### notification.listeners.NotificationPathPart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTOOPEN", 
    "COUNT", 
    "HEADER", 
    "MAIN", 
    "TEXT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### notification.listeners.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.NotificationsListeners

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.NotificationsListeners.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.NotificationsListeners", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.NotificationsListeners.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.NotificationsListeners", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.OWNS_FREE_XP_VEHICLE_NOTIFICATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.PERSONAL_EXCHANGE_RATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EXCHANGE_TYPE_EXP", 
    "EXCHANGE_TYPE_GOLD", 
    "NOTIFICATION_TYPE_FACTOR", 
    "NOTIFICATION_TYPE_INT", 
    "NOTIFICATION_TYPE_TEMP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.PLAYER_SUBSCRIPTIONS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.PM3NotificationListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PM3NotificationListener__allCampaignsSwitcherNotify", 
    "_PM3NotificationListener__campaignSwitcherNotify", 
    "_PM3NotificationListener__eventsCache", 
    "_PM3NotificationListener__getCampaignName", 
    "_PM3NotificationListener__lobbyContext", 
    "_PM3NotificationListener__missionSwitcherNotify", 
    "_PM3NotificationListener__onServerSettingsChange", 
    "_PM3NotificationListener__onSettingsCacheSynced", 
    "_PM3NotificationListener__operationSwitcherNotify", 
    "_PM3NotificationListener__pushMessage", 
    "_PM3NotificationListener__settingsCache", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.PM3NotificationListener._PM3NotificationListener__allCampaignsSwitcherNotify

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3NotificationListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3NotificationListener._PM3NotificationListener__campaignSwitcherNotify

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3NotificationListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3NotificationListener._PM3NotificationListener__getCampaignName

- Kind: method
- Signature: (self, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3NotificationListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3NotificationListener._PM3NotificationListener__missionSwitcherNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3NotificationListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3NotificationListener._PM3NotificationListener__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3NotificationListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3NotificationListener._PM3NotificationListener__onSettingsCacheSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3NotificationListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3NotificationListener._PM3NotificationListener__operationSwitcherNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3NotificationListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3NotificationListener._PM3NotificationListener__pushMessage

- Kind: method
- Signature: (text, priority, messageType, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3NotificationListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "text", 
      "priority", 
      "messageType", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3NotificationListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3NotificationListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3NotificationListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3NotificationListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3QuestDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PM3QuestDecorator__lobbyContext", 
    "_PM3QuestDecorator__onServerSettingsChange", 
    "_branchName", 
    "_getBtnState", 
    "_getButtonType", 
    "_updateButtonsState", 
    "clear", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.listeners.PM3QuestDecorator._PM3QuestDecorator__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3QuestDecorator._getBtnState

- Kind: method
- Signature: (self, lock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3QuestDecorator._getButtonType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3QuestDecorator._updateButtonsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3QuestDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM3QuestDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PM4QuestDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_branchName"
  ], 
  "bases": [
    "notification.decorators.PM3QuestDecorator"
  ]
}

### notification.listeners.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### notification.listeners.PM_SWITCHES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

### notification.listeners.PROGRESSIVE_REWARD_VISITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.PetSystemDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PetSystemDecorator__appLoader", 
    "_PetSystemDecorator__hangarSwitchController", 
    "_PetSystemDecorator__lobbyContext", 
    "_PetSystemDecorator__onServerSettingsChange", 
    "_PetSystemDecorator__petController", 
    "_changeHangarSpace", 
    "_make", 
    "_updateButtonsState", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.listeners.PetSystemDecorator._PetSystemDecorator__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PetSystemDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PetSystemDecorator._changeHangarSpace

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PetSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1760, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.PetSystemDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PetSystemDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PetSystemDecorator._updateButtonsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PetSystemDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PetSystemDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PetSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PostProgressionDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_PostProgressionDecorator__appLoader", 
    "_make"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.listeners.PostProgressionDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PostProgressionDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInviteDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createdAt", 
    "_make", 
    "clear", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "prbInvites", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.listeners.PrbInviteDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInviteDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInviteDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInviteDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInviteDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInviteDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInviteDecorator.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.PrbInviteDecorator"
}

### notification.listeners.PrbInviteDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PrbInvitesListener__addInvites", 
    "_PrbInvitesListener__onInventoryUpdated", 
    "_PrbInvitesListener__onInviteListInited", 
    "_PrbInvitesListener__onInviteListModified", 
    "_PrbInvitesListener__updateInvites", 
    "onDequeued", 
    "onEnqueued", 
    "onPrbEntitySwitched", 
    "onTeamStatesReceived", 
    "onUnitFlagsChanged", 
    "prbInvites", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### notification.listeners.PrbInvitesListener._PrbInvitesListener__addInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener._PrbInvitesListener__onInventoryUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 673, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener._PrbInvitesListener__onInviteListInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener._PrbInvitesListener__onInviteListModified

- Kind: method
- Signature: (self, added, changed, deleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "added", 
      "changed", 
      "deleted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener._PrbInvitesListener__updateInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "team1State", 
      "team2State"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.PrbInvitesListener"
}

### notification.listeners.PrbInvitesListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrbInvitesListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrbInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.PrestigeFirstEntryDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PrestigeFirstEntryDecorator__makeEntity", 
    "_PrestigeFirstEntryDecorator__makeSettings", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.listeners.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeEntity

- Kind: method
- Signature: (self, message, linkageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeFirstEntryDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "linkageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeFirstEntryDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeFirstEntryDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeFirstEntryDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeFirstEntryDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeFirstEntryDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PrestigeListener__PRESTIGE_MESSAGES", 
    "_PrestigeListener__START_ENTITY_ID", 
    "_PrestigeListener__itemsCache", 
    "_PrestigeListener__lobbyContext", 
    "_PrestigeListener__onServerSettingsChange", 
    "_PrestigeListener__onVehicleBecomeElite", 
    "_PrestigeListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.PrestigeListener._PrestigeListener__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeListener._PrestigeListener__onVehicleBecomeElite

- Kind: method
- Signature: (self, *vehicleIntCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2805, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.PrestigeListener._PrestigeListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeLvlUpDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrestigeLvlUpDecorator__appLoader", 
    "_PrestigeLvlUpDecorator__lobbyContext", 
    "_PrestigeLvlUpDecorator__onServerSettingsChange", 
    "_make", 
    "_updateButtonsState", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.listeners.PrestigeLvlUpDecorator._PrestigeLvlUpDecorator__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeLvlUpDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeLvlUpDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeLvlUpDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeLvlUpDecorator._updateButtonsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeLvlUpDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.PrestigeLvlUpDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.PrestigeLvlUpDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ProgressiveRewardDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTITY_ID", 
    "_make", 
    "decrementCounterOnHidden", 
    "getGroup", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.listeners.ProgressiveRewardDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ProgressiveRewardDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ProgressiveRewardDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ProgressiveRewardDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ProgressiveRewardDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ProgressiveRewardDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ProgressiveRewardDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ProgressiveRewardDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ProgressiveRewardDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ProgressiveRewardDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ProgressiveRewardListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ProgressiveRewardListener__lobbyContext", 
    "_ProgressiveRewardListener__onServerSettingsChange", 
    "_ProgressiveRewardListener__update", 
    "_ProgressiveRewardListener__widgetWasShown", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ProgressiveRewardListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ProgressiveRewardListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__widgetWasShown

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ProgressiveRewardListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ProgressiveRewardListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ProgressiveRewardListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ProgressiveRewardListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ProgressiveRewardListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RECRUITS_NOTIFICATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.RecertificationFormStateListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RecertificationFormStateListener__goodiesCache", 
    "_RecertificationFormStateListener__lobbyContext", 
    "_RecertificationFormStateListener__onServerSettingsChange", 
    "_getState", 
    "_state", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.RecertificationFormStateListener._RecertificationFormStateListener__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecertificationFormStateListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecertificationFormStateListener._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecertificationFormStateListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecertificationFormStateListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecertificationFormStateListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecertificationFormStateListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecertificationFormStateListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_INCREASE_LIMIT_LOGIN", 
    "_RecruitReminderListener__ENTITY_ID", 
    "_RecruitReminderListener__eventsCache", 
    "_RecruitReminderListener__loginManager", 
    "_RecruitReminderListener__onAccountSettingsChanging", 
    "_RecruitReminderListener__tryNotify", 
    "_cmpNotifications", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### notification.listeners.RecruitReminderListener._RecruitReminderListener__onAccountSettingsChanging

- Kind: method
- Signature: (self, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderListener._RecruitReminderListener__tryNotify

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderListener._cmpNotifications

- Kind: method
- Signature: (self, new, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "new", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderListener._createNotificationData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recruits"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.RecruitReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isShouldCountOnlyOnce", 
    "update"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.RecruitReminderMessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderMessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderMessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderMessageDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RecruitReminderMessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RecruitReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.RewardNotificationLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

### notification.listeners.RewardNotificationLogger.handleClickAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RewardNotificationLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.RewardNotificationLogger.handleDisplayedAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.RewardNotificationLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.SENIORITY_AWARDS_COINS_REMINDER_SHOWN_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.SERVER_CMD_BP_EXTRA_FINISH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.SERVER_CMD_BP_EXTRA_WILL_END_SOON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.SERVER_CMD_BP_GAMEMODE_ENABBLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.SYNC_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "APPS", 
    "CLAN_INFO", 
    "INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### notification.listeners.SYSTEM_MESSAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1490, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_

### notification.listeners.SYSTEM_MESSAGES.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Kind: method
- Signature: (cls, extra, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "extra", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SYSTEM_MESSAGES.getWalletStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SYSTEM_MESSAGES.prebattle_request_name

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SYSTEM_MESSAGES.unit_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SYSTEM_MESSAGES.unit_notification

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SYSTEM_MESSAGES.unit_notification_divisiontype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SYSTEM_MESSAGES.unit_warnings

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SYSTEM_MESSAGES.unitbrowser_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "decrementCounterOnHidden", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.SeniorityAwardsDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsLogSpaces

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HANGAR", 
    "NOTIFICATION_CENTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### notification.listeners.SeniorityAwardsManualClaimListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SeniorityAwardsManualClaimListener__ENTITY_ID", 
    "_SeniorityAwardsManualClaimListener__NotifyHandler", 
    "_SeniorityAwardsManualClaimListener__TEMPLATE", 
    "_SeniorityAwardsManualClaimListener__TYPE", 
    "_SeniorityAwardsManualClaimListener__limitedUIController", 
    "_SeniorityAwardsManualClaimListener__seniorityAwardCtrl", 
    "_SeniorityAwardsManualClaimListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.SeniorityAwardsManualClaimListener._SeniorityAwardsManualClaimListener__NotifyHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsManualClaimListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2247, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsManualClaimListener._SeniorityAwardsManualClaimListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsManualClaimListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsManualClaimListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsManualClaimListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsManualClaimListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsManualClaimListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsStateListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SeniorityAwardsStateListener__checkLastEventState", 
    "_SeniorityAwardsStateListener__pushPause", 
    "_SeniorityAwardsStateListener__pushPauseFinished", 
    "_SeniorityAwardsStateListener__seniorityAwardCtrl", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.SeniorityAwardsStateListener._SeniorityAwardsStateListener__checkLastEventState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsStateListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsStateListener._SeniorityAwardsStateListener__pushPause

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsStateListener", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsStateListener._SeniorityAwardsStateListener__pushPauseFinished

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsStateListener", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsStateListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsStateListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsStateListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsStateListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsStorageKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SENIORITY_AWARDS_ON_PAUSE_NOTIFICATION_SHOWED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### notification.listeners.SeniorityAwardsTokenListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SeniorityAwardsTokenListener__DAYS_BETWEEN_NOTIFICATIONS", 
    "_SeniorityAwardsTokenListener__ENTITY_ID", 
    "_SeniorityAwardsTokenListener__TEMPLATE", 
    "_SeniorityAwardsTokenListener__TYPE", 
    "_SeniorityAwardsTokenListener__isFirstEntry", 
    "_SeniorityAwardsTokenListener__itemsCache", 
    "_SeniorityAwardsTokenListener__onBalanceUpdate", 
    "_SeniorityAwardsTokenListener__onUpdated", 
    "_SeniorityAwardsTokenListener__seniorityAwardCtrl", 
    "_SeniorityAwardsTokenListener__tryNotify", 
    "_SeniorityAwardsTokenListener__updateLastShownTimestamp", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__isFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__onBalanceUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2166, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__onUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__updateLastShownTimestamp

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsTokenListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsTokenListener._createNotificationData

- Kind: method
- Signature: (self, priority, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "priority"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.SeniorityAwardsTokenListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsTokenListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsTokenListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsVehicleSelectionListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SeniorityAwardsVehicleSelectionListener__ENTITY_ID", 
    "_SeniorityAwardsVehicleSelectionListener__PRIORITY", 
    "_SeniorityAwardsVehicleSelectionListener__TEMPLATE", 
    "_SeniorityAwardsVehicleSelectionListener__TYPE", 
    "_SeniorityAwardsVehicleSelectionListener__onUpdated", 
    "_SeniorityAwardsVehicleSelectionListener__onVehicleSelectionChanged", 
    "_SeniorityAwardsVehicleSelectionListener__seniorityAwardCtrl", 
    "_SeniorityAwardsVehicleSelectionListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__onUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__onVehicleSelectionChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2386, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsVehicleSelectionListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsVehicleSelectionListener._createNotificationData

- Kind: method
- Signature: (self, priority, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "priority"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.SeniorityAwardsVehicleSelectionListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SeniorityAwardsVehicleSelectionListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SeniorityAwardsVehicleSelectionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ServiceChannelListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ServiceChannelListener__getMessageDecorator", 
    "_ServiceChannelListener__isCollectionsSMType", 
    "_ServiceChannelListener__isCollectionsSysMessageTypes", 
    "_ServiceChannelListener__makeNotification", 
    "_ServiceChannelListener__needToLowerPriority", 
    "_ServiceChannelListener__onMessageReceived", 
    "proto", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.ServiceChannelListener._ServiceChannelListener__getMessageDecorator

- Kind: method
- Signature: (self, settings, messageType, messageSubtype)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ServiceChannelListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "settings", 
      "messageType", 
      "messageSubtype"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ServiceChannelListener._ServiceChannelListener__isCollectionsSMType

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ServiceChannelListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ServiceChannelListener._ServiceChannelListener__isCollectionsSysMessageTypes

- Kind: method
- Signature: (self, messageType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ServiceChannelListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ServiceChannelListener._ServiceChannelListener__makeNotification

- Kind: method
- Signature: (self, clientID, formatted, settings, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ServiceChannelListener", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "clientID", 
      "formatted", 
      "settings", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ServiceChannelListener._ServiceChannelListener__needToLowerPriority

- Kind: method
- Signature: (self, messageType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ServiceChannelListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ServiceChannelListener._ServiceChannelListener__onMessageReceived

- Kind: method
- Signature: (self, clientID, formatted, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ServiceChannelListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clientID", 
      "formatted", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ServiceChannelListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ServiceChannelListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.ServiceChannelListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.ServiceChannelListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### notification.listeners.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SkillTreePerkAvailableListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_SkillTreePerkAvailableListener__ENTITY_ID", 
    "_SkillTreePerkAvailableListener__getCurrentViewVehicleCD", 
    "_SkillTreePerkAvailableListener__itemsCache", 
    "_SkillTreePerkAvailableListener__onVehicleXPUpdated", 
    "_SkillTreePerkAvailableListener__processVehicle", 
    "_SkillTreePerkAvailableListener__processVehicles", 
    "_SkillTreePerkAvailableListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "_notifyOrRemove", 
    "_removeNotification", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__getCurrentViewVehicleCD

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__onVehicleXPUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__processVehicle

- Kind: method
- Signature: (self, vehCD, isCurrentViewVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehCD", 
      "isCurrentViewVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__processVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SkillTreePerkAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SkillTreePerkAvailableListener._createNotificationData

- Kind: method
- Signature: (self, priority, vehCD, nodeID, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "priority", 
      "vehCD", 
      "nodeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.SkillTreePerkAvailableListener._notifyOrRemove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isAdding", 
      "isStateChanged"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.SkillTreePerkAvailableListener._removeNotification

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.SkillTreePerkAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SkillTreePerkAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SkillTreePerkAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 3298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.StatusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### notification.listeners.SwitchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### notification.listeners.SwitcherListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SwitcherListener__addMessage", 
    "_SwitcherListener__fillCurrentStates", 
    "_SwitcherListener__lobbyContext", 
    "_SwitcherListener__onServerSettingsChange", 
    "slots", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.SwitcherListener._SwitcherListener__addMessage

- Kind: method
- Signature: (self, featureName, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SwitcherListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "featureName", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SwitcherListener._SwitcherListener__fillCurrentStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SwitcherListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SwitcherListener._SwitcherListener__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SwitcherListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SwitcherListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SwitcherListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.SwitcherListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.SwitcherListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### notification.listeners.TankPremiumListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_TankPremiumListener__addListeners", 
    "_TankPremiumListener__gameSession", 
    "_TankPremiumListener__itemsCache", 
    "_TankPremiumListener__lobbyContext", 
    "_TankPremiumListener__onTankPremiumActiveChanged", 
    "_TankPremiumListener__removeListeners", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.TankPremiumListener._TankPremiumListener__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TankPremiumListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TankPremiumListener._TankPremiumListener__onTankPremiumActiveChanged

- Kind: method
- Signature: (self, isPremActive, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TankPremiumListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremActive"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1511, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.TankPremiumListener._TankPremiumListener__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TankPremiumListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TankPremiumListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TankPremiumListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TankPremiumListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TankPremiumListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.USER_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.UpgradeTrophyDeviceListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_UpgradeTrophyDeviceListener__enabled", 
    "_UpgradeTrophyDeviceListener__lobbyContext", 
    "_UpgradeTrophyDeviceListener__onServerSettingsChange", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.UpgradeTrophyDeviceListener._UpgradeTrophyDeviceListener__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UpgradeTrophyDeviceListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UpgradeTrophyDeviceListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UpgradeTrophyDeviceListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UpgradeTrophyDeviceListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UpgradeTrophyDeviceListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.UsersInfoHelper.buildGuiUserData

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.fini

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.getContact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.getGuiUserData

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.getGuiUserDataWithStatus

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.getGuiUserName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "formatter", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.getGuiUserRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userDbID", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.getUserClanAbbrev

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.getUserName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.getUserRating

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.getUserRegionCode

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.getUserTags

- Kind: method
- Signature: (self, userID, igrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "igrType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.onUserClanAbbrevsReceived

- Kind: method
- Signature: (self, abbrevs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "abbrevs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.onUserNamesReceived

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.onUserRatingsReceived

- Kind: method
- Signature: (self, ratings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ratings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.UsersInfoHelper.syncUsersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.VEH_SKILL_TREE_POPUP_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.VEH_SKILL_TREE_RECORDED_NOFITICATION_NODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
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

### notification.listeners.VehSkillTreePerkAvailableDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.VehSkillTreePerkAvailableDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.VehSkillTreePerkAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.VehSkillTreePerkAvailableDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.VehSkillTreePerkAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.VehSkillTreePerkAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.VehSkillTreePerkAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.VehSkillTreePerkAvailableDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.VehSkillTreePerkAvailableDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.VehSkillTreePerkAvailableDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.VehSkillTreePerkAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.VehiclePostProgressionUnlockListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehiclePostProgressionUnlockListener__itemsCache", 
    "_VehiclePostProgressionUnlockListener__onVehicleBecomeElite", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners.VehiclePostProgressionUnlockListener._VehiclePostProgressionUnlockListener__onVehicleBecomeElite

- Kind: method
- Signature: (self, *vehicleIntCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.VehiclePostProgressionUnlockListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.VehiclePostProgressionUnlockListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.VehiclePostProgressionUnlockListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.VehiclePostProgressionUnlockListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.VehiclePostProgressionUnlockListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.VehicleSelectionNotificationLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

### notification.listeners.VehicleSelectionNotificationLogger.handleClickAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.VehicleSelectionNotificationLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.VehicleSelectionNotificationLogger.handleDisplayedAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.VehicleSelectionNotificationLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### notification.listeners.WDR_CURRENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners.WGNCPopUpDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_WGNCPopUpDecorator__receivedAt", 
    "_itemName", 
    "_make", 
    "_makeButtonsLayout", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.listeners.WGNCPopUpDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WGNCPopUpDecorator._makeButtonsLayout

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WGNCPopUpDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WGNCPopUpDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WGNCPopUpDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WGNCPopUpDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WGNCPopUpDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WGNC_DATA_PROXY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BECOME_RECRUITER", 
    "CLAN_APP", 
    "CLAN_APP_ACCEPTED", 
    "CLAN_APP_ACCEPTED_FOR_MEMBERS", 
    "CLAN_APP_DECLINED", 
    "CLAN_APP_DECLINED_FOR_MEMBERS", 
    "CLAN_INVITE", 
    "CLAN_INVITES_CREATED", 
    "CLAN_INVITE_ACCEPTED", 
    "CLAN_INVITE_DECLINED", 
    "CLAN_SUPPLY_QUEST_UPDATE", 
    "INTEGRATED_AUCTION_RATE_BELOW_COMPETITIVE", 
    "INTEGRATED_AUCTION_RATE_ERROR", 
    "INTEGRATED_AUCTION_RATE_LOST", 
    "MAPBOX_EVENT_ENDED_NOTIFICATION", 
    "MAPBOX_EVENT_STARTED_NOTIFICATION", 
    "MAPBOX_REWARD_RECEIVED_NOTIFICATION", 
    "MAPBOX_SURVEY_AVAILABLE_NOTIFICATION", 
    "PAYMENT_METHOD_CHANGE_NOTIFICATION", 
    "SHOW_IN_BROWSER", 
    "SHOW_PROMO_TEASER", 
    "SHOW_REFERRAL_WINDOW", 
    "UNDEFINED", 
    "UPDATE_CLAN_NOTIFICATION", 
    "UPDATE_REFERRAL_BUBBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.WinbackSelectableRewardReminder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_WinbackSelectableRewardReminder__ENTITY_ID", 
    "_WinbackSelectableRewardReminder__addListeners", 
    "_WinbackSelectableRewardReminder__itemsCache", 
    "_WinbackSelectableRewardReminder__removeListeners", 
    "_WinbackSelectableRewardReminder__tryNotify", 
    "_WinbackSelectableRewardReminder__winbackController", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### notification.listeners.WinbackSelectableRewardReminder._WinbackSelectableRewardReminder__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WinbackSelectableRewardReminder._WinbackSelectableRewardReminder__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WinbackSelectableRewardReminder._WinbackSelectableRewardReminder__tryNotify

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2677, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.WinbackSelectableRewardReminder._createDecorator

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WinbackSelectableRewardReminder.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WinbackSelectableRewardReminder.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WinbackSelectableRewardReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WinbackSelectableRewardReminderDecorator__makeEntity", 
    "_WinbackSelectableRewardReminderDecorator__makeSettings", 
    "getGroup", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.listeners.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WinbackSelectableRewardReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WinbackSelectableRewardReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.WinbackSelectableRewardReminderDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.WinbackSelectableRewardReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.XMPP_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_ITEMS", 
    "EMPTY_ITEM", 
    "PERSISTENT_BLOCKING_LIST", 
    "ROSTER_BLOCK_ITEM", 
    "ROSTER_BLOCK_ITEMS", 
    "ROSTER_ITEM", 
    "ROSTER_ITEMS", 
    "ROSTER_LIST", 
    "SUB_PENDING", 
    "SUB_PENDING_ITEMS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.XpTranslationRatesDiscountsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EXCHANGE_TYPE", 
    "_TYPE", 
    "_discountTypeName"
  ], 
  "bases": [
    "notification.listeners.BaseExchangeRateWithDiscountsListener"
  ]
}

### notification.listeners.XpTranslationRatesDiscountsListener._discountTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.XpTranslationRatesDiscountsListener"
}

### notification.listeners._ClanAppsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ClanAppsListener__addUserNotification", 
    "_ClanAppsListener__updateNotificationState", 
    "_TYPES_EXPECTED_USERS_NAMES", 
    "_addMultiNotification", 
    "_addSingleNotification", 
    "_canBeShown", 
    "_getMultiNotification", 
    "_getNewReceivedItemType", 
    "_getStoredReceivedItems", 
    "_onProxyDataItemShow", 
    "_removeAllNotifications", 
    "_updateAllNotifications", 
    "onAccountClanProfileChanged", 
    "onClanAppStateChanged", 
    "onUserNamesReceived", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._ClanNotificationsCommonListener", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

### notification.listeners._ClanAppsListener._ClanAppsListener__addUserNotification

- Kind: method
- Signature: (self, clazz, args, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clazz", 
      "args", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener._ClanAppsListener__updateNotificationState

- Kind: method
- Signature: (self, appId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appId", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener._addMultiNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener._addSingleNotification

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners._ClanAppsListener._canBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener._getMultiNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener._getNewReceivedItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener._getStoredReceivedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener._onProxyDataItemShow

- Kind: method
- Signature: (self, notID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener._removeAllNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener._updateAllNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener.onAccountClanProfileChanged

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "profile"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener.onClanAppStateChanged

- Kind: method
- Signature: (self, appId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appId", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener.onUserNamesReceived

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanAppsListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanAppsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_addMultiNotification", 
    "_addSingleNotification", 
    "_canBeShown", 
    "_getMultiNotification", 
    "_getNewReceivedItemType", 
    "_getNotMarkedItemsByType", 
    "_getStoredReceivedItems", 
    "_onProxyDataItemShow", 
    "_removeAllNotifications", 
    "_removeNotifications", 
    "_updateAllNotifications", 
    "onAccountClanProfileChanged", 
    "onClanEnableChanged", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._WGNCNotificationListener", 
    "gui.clans.clan_helpers.ClanListener"
  ]
}

### notification.listeners._ClanNotificationsCommonListener._addMultiNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener._addSingleNotification

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener._canBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener._getMultiNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener._getNewReceivedItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener._getNotMarkedItemsByType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener._getStoredReceivedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener._onProxyDataItemShow

- Kind: method
- Signature: (self, notID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener._removeAllNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener._removeNotifications

- Kind: method
- Signature: (self, notificationList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificationList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener._updateAllNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener.onAccountClanProfileChanged

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "profile"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener.onClanEnableChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanNotificationsCommonListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanNotificationsCommonListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClanPersonalInvitesListener__updateNotificationsByTypes", 
    "_INVITES_ENTITY_ID", 
    "_addMultiNotification", 
    "_addSingleNotification", 
    "_canBeShown", 
    "_getMultiNotification", 
    "_getNewReceivedItemType", 
    "_onProxyDataItemShow", 
    "_removeAllNotifications", 
    "_updateAllNotifications", 
    "onAccountClanProfileChanged", 
    "onAccountWebVitalInfoChanged", 
    "onClanInvitesStateChanged"
  ], 
  "bases": [
    "notification.listeners._ClanNotificationsCommonListener"
  ]
}

### notification.listeners._ClanPersonalInvitesListener._ClanPersonalInvitesListener__updateNotificationsByTypes

- Kind: method
- Signature: (self, notifTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notifTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener._addMultiNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener._addSingleNotification

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener._canBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener._getMultiNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener._getNewReceivedItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener._onProxyDataItemShow

- Kind: method
- Signature: (self, notID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener._removeAllNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener._updateAllNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener.onAccountClanProfileChanged

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "profile"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener.onAccountWebVitalInfoChanged

- Kind: method
- Signature: (self, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._ClanPersonalInvitesListener.onClanInvitesStateChanged

- Kind: method
- Signature: (self, inviteIds, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._ClanPersonalInvitesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "inviteIds", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._FUNCTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.listeners._FeatureState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "OFF", 
    "ON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners._NotificationListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners._NotificationListener.request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._NotificationListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._NotificationListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._NotificationListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._NotificationListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._NotificationListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_StateExtractor__lobbyContext", 
    "getAdditionalBonusState", 
    "getCollectorVehicleState", 
    "getDailyQuestsState", 
    "getDogTagsUnlockingState", 
    "getFreeXpReserveState", 
    "getMapsTrainingState", 
    "getNDQState", 
    "getPiggyBankState", 
    "getPlayerSubscriptionsState", 
    "getPreferredMapsState", 
    "getPremQuestsState", 
    "getSquadPremiumState", 
    "getW2gtState", 
    "getWeeklyQuestsState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners._StateExtractor.getAdditionalBonusState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getCollectorVehicleState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getDailyQuestsState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getDogTagsUnlockingState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getFreeXpReserveState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getMapsTrainingState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getNDQState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getPiggyBankState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getPlayerSubscriptionsState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getPreferredMapsState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getPremQuestsState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getSquadPremiumState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getW2gtState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._StateExtractor.getWeeklyQuestsState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._StateExtractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._WGNCListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_WGNCListener__onItemShowByAction", 
    "_WGNCListener__onItemShowByDefault", 
    "_WGNCListener__onItemUpdatedByAction", 
    "onProviderEnabled", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._WGNCNotificationListener"
  ]
}

### notification.listeners._WGNCListener._WGNCListener__onItemShowByAction

- Kind: method
- Signature: (self, notID, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._WGNCListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._WGNCListener._WGNCListener__onItemShowByDefault

- Kind: method
- Signature: (self, notID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._WGNCListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._WGNCListener._WGNCListener__onItemUpdatedByAction

- Kind: method
- Signature: (self, notID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._WGNCListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._WGNCListener.onProviderEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._WGNCListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._WGNCListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._WGNCListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._WGNCListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._WGNCListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._WGNCListenersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners._WGNCListenersContainer.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._WGNCListenersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._WGNCListenersContainer.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._WGNCListenersContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._WGNCNotificationListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onProviderEnabled"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.listeners._WGNCNotificationListener.onProviderEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners._WGNCNotificationListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners._logger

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

### notification.listeners.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.collectAllNotificationsListeners

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### notification.listeners.findActiveWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### notification.listeners.g_playerEvents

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

### notification.listeners.getAllRecruitsInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.getCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/cache.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.getCheapestAvailablePerk

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.getFreeXpEarningVehicles

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.getIsStartFinishNotificationsVisible

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/utils.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.getTextResource

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.getTimestampByStrDate

- Kind: function
- Signature: (dateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.isCollectionRenewSeen

- Kind: function
- Signature: (collectionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "collectionID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/account_settings.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.isCollectionStartedSeen

- Kind: function
- Signature: (collectionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "collectionID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/account_settings.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.isCollectionsUpdatedEntrySeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/account_settings.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.isFirstEntryNotificationShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.isInClanEnterCooldown

- Kind: function
- Signature: (clanCooldownTill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "clanCooldownTill"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.isSeniorityAwardsSystemNotificationShowed

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.mapGradeIDToUI

- Kind: function
- Signature: (gradeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gradeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prestige/prestige_helpers.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.listeners.prbInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### notification.listeners.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### notification.listeners.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### notification.listeners.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.listeners.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.range"
}

### notification.listeners.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.range"
}

### notification.listeners.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.listeners.range"
}

### notification.listeners.registerNotificationsListeners

- Kind: function
- Signature: (listenerClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "listenerClasses"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.serverSettingsChangeListener

- Kind: function
- Signature: (*configKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3227, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.listeners.setCollectionStartedSeen

- Kind: function
- Signature: (collectionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "collectionID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/account_settings.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.setFirstEntryNotificationShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.listeners.setSeniorityAwardEventStateSetting

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.showInvitationInWindowsBar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.listeners.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.listeners.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings._getValue (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings._readSection (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings._readUserSection (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings._setValue (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.clearCache (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.clearVersionedRules (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.completeVersionedRules (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.convert (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getBattleHints (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getCounters (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getFavorites (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getFilter (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getFilterDefault (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getFilterDefaults (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getManualData (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getNewbieHints (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getNotificationDefault (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getNotifications (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getSessionSettings (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getSettings (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getSettingsDefault (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getUIFlag (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.isCleanPC (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.rebindKey (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setBattleHints (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setCounters (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setFavorites (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setFilter (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setManualData (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setNewbieHints (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setNotifications (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setSessionSettings (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setSettings (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setUIFlag (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- notification.listeners.AccountSettings — DECLARES_METHOD → notification.listeners.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- notification.listeners.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_METHOD → notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__tryNotify (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_METHOD → notification.listeners.BaseExchangeRateWithDiscountsListener._createDecorator (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_METHOD → notification.listeners.BaseExchangeRateWithDiscountsListener._createNotificationData (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_METHOD → notification.listeners.BaseExchangeRateWithDiscountsListener._onUpdate (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_METHOD → notification.listeners.BaseExchangeRateWithDiscountsListener.start (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_METHOD → notification.listeners.BaseExchangeRateWithDiscountsListener.stop (Runtime class dictionary)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_PROPERTY → notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__discountEndTime (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_PROPERTY → notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__discountInformation (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_PROPERTY → notification.listeners.BaseExchangeRateWithDiscountsListener._BaseExchangeRateWithDiscountsListener__discountShowFormat (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_PROPERTY → notification.listeners.BaseExchangeRateWithDiscountsListener._discountPercent (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_PROPERTY → notification.listeners.BaseExchangeRateWithDiscountsListener._discountTypeName (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener — DECLARES_PROPERTY → notification.listeners.BaseExchangeRateWithDiscountsListener._exchangeRate (Runtime property descriptor)
- notification.listeners.BaseExchangeRateWithDiscountsListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.BaseReminderListener — DECLARES_METHOD → notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- notification.listeners.BaseReminderListener — DECLARES_METHOD → notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- notification.listeners.BaseReminderListener — DECLARES_METHOD → notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- notification.listeners.BaseReminderListener — DECLARES_METHOD → notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- notification.listeners.BaseReminderListener — DECLARES_METHOD → notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- notification.listeners.BaseReminderListener — DECLARES_METHOD → notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- notification.listeners.BaseReminderListener — DECLARES_METHOD → notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- notification.listeners.BaseReminderListener — DECLARES_METHOD → notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- notification.listeners.BaseReminderListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__onStateChanged (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__update (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator._BattleMattersReminderDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator._getButtonState (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator._getEvents (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator._make (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator._subscribe (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator._unsubscribe (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator.clear (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator.getGroup (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator.getType (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator.isPinned (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — DECLARES_METHOD → notification.listeners.BattleMattersReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.BattleMattersReminderDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__isLongTimeWithoutProgress (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__isShowedToday (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__isToday (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__onBackFromBattle (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__onProgressReset (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__onStateChanged (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener._BattleMattersTaskReminderListener__tryNotify (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener._createDecorator (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener._createNotificationData (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener._getEvents (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener.start (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — DECLARES_METHOD → notification.listeners.BattleMattersTaskReminderListener.stop (Runtime class dictionary)
- notification.listeners.BattleMattersTaskReminderListener — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- notification.listeners.BattleMattersTaskReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.BattleMatters — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__checkAndNotify (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__checkAndNotifyOtherBattleTypes (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__initArenaBonusTypeEnabledStates (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__notifyExtraWillEndSoon (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__notifyFinishExtra (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__notifyGamemodeEnabled (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__notifyStartExtra (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__onBattlePassSettingsChange (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__onEventNotification (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__onSeasonStateChange (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__pushBattleRoyaleEnableChange (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__pushComp7LightModeChanged (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__pushComp7ModeChanged (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__pushEnableChangeRanked (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__pushEnableChangedForArenaBonusType (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__pushEnabled (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__pushEpicBattleModeChanged (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__pushFinished (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__pushPause (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener._BattlePassListener__pushStarted (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener.start (Runtime class dictionary)
- notification.listeners.BattlePassListener — DECLARES_METHOD → notification.listeners.BattlePassListener.stop (Runtime class dictionary)
- notification.listeners.BattlePassListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.BattlePassLockButtonDecorator — DECLARES_METHOD → notification.listeners.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__update (Runtime class dictionary)
- notification.listeners.BattlePassLockButtonDecorator — DECLARES_METHOD → notification.listeners.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.BattlePassLockButtonDecorator — DECLARES_METHOD → notification.listeners.BattlePassLockButtonDecorator._make (Runtime class dictionary)
- notification.listeners.BattlePassLockButtonDecorator — DECLARES_METHOD → notification.listeners.BattlePassLockButtonDecorator.clear (Runtime class dictionary)
- notification.listeners.BattlePassLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.BattlePassSwitchChapterReminderDecorator — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminderDecorator — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminderDecorator — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminderDecorator.getGroup (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminderDecorator — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminderDecorator.getType (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminderDecorator — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminderDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.BattlePassSwitchChapterReminder — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminder._BattlePassSwitchChapterReminder__addListeners (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminder._BattlePassSwitchChapterReminder__removeListeners (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminder._BattlePassSwitchChapterReminder__tryNotify (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminder._createDecorator (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminder.start (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder — DECLARES_METHOD → notification.listeners.BattlePassSwitchChapterReminder.stop (Runtime class dictionary)
- notification.listeners.BattlePassSwitchChapterReminder — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.C11nMessageDecorator — DECLARES_METHOD → notification.listeners.C11nMessageDecorator._changeHangarSpace (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator — DECLARES_METHOD → notification.listeners.C11nMessageDecorator._getIsLocked (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator — DECLARES_METHOD → notification.listeners.C11nMessageDecorator._getLockAliases (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator — DECLARES_METHOD → notification.listeners.C11nMessageDecorator._getVehicle (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator — DECLARES_METHOD → notification.listeners.C11nMessageDecorator._onDequeued (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator — DECLARES_METHOD → notification.listeners.C11nMessageDecorator._updateButtons (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator — DECLARES_METHOD → notification.listeners.C11nMessageDecorator.clear (Runtime class dictionary)
- notification.listeners.C11nMessageDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.C11nProgressiveItemDecorator — DECLARES_METHOD → notification.listeners.C11nProgressiveItemDecorator._C11nProgressiveItemDecorator__setTooltip (Runtime class dictionary)
- notification.listeners.C11nProgressiveItemDecorator — DECLARES_METHOD → notification.listeners.C11nProgressiveItemDecorator._updateButtonsState (Runtime class dictionary)
- notification.listeners.C11nProgressiveItemDecorator — INHERITS → notification.decorators.C11nMessageDecorator (Runtime class __bases__)
- notification.listeners.C2DProgressionStyleDecorator — DECLARES_METHOD → notification.listeners.C2DProgressionStyleDecorator._getIsLocked (Runtime class dictionary)
- notification.listeners.C2DProgressionStyleDecorator — DECLARES_METHOD → notification.listeners.C2DProgressionStyleDecorator._getVehicle (Runtime class dictionary)
- notification.listeners.C2DProgressionStyleDecorator — DECLARES_METHOD → notification.listeners.C2DProgressionStyleDecorator.clear (Runtime class dictionary)
- notification.listeners.C2DProgressionStyleDecorator — INHERITS → notification.decorators.C11nMessageDecorator (Runtime class __bases__)
- notification.listeners.CLANS — DECLARES_METHOD → notification.listeners.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- notification.listeners.CLANS — DECLARES_METHOD → notification.listeners.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- notification.listeners.CLANS — DECLARES_METHOD → notification.listeners.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- notification.listeners.CLANS — DECLARES_METHOD → notification.listeners.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- notification.listeners.CLANS — DECLARES_METHOD → notification.listeners.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- notification.listeners.CLANS — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.CLAN_APPLICATION_STATES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.listeners.ChallengesListener — DECLARES_METHOD → notification.listeners.ChallengesListener._ChallengesListener__hasReminderNotification (Runtime class dictionary)
- notification.listeners.ChallengesListener — DECLARES_METHOD → notification.listeners.ChallengesListener._ChallengesListener__pushNotification (Runtime class dictionary)
- notification.listeners.ChallengesListener — DECLARES_METHOD → notification.listeners.ChallengesListener._ChallengesListener__pushReminderNotification (Runtime class dictionary)
- notification.listeners.ChallengesListener — DECLARES_METHOD → notification.listeners.ChallengesListener._ChallengesListener__pushStartNotification (Runtime class dictionary)
- notification.listeners.ChallengesListener — DECLARES_METHOD → notification.listeners.ChallengesListener.start (Runtime class dictionary)
- notification.listeners.ChallengesListener — DECLARES_METHOD → notification.listeners.ChallengesListener.stop (Runtime class dictionary)
- notification.listeners.ChallengesListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.ChallengesReminderDecorator — DECLARES_METHOD → notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator — DECLARES_METHOD → notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator — DECLARES_METHOD → notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__update (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator — DECLARES_METHOD → notification.listeners.ChallengesReminderDecorator._ChallengesReminderDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator — DECLARES_METHOD → notification.listeners.ChallengesReminderDecorator._getEvents (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator — DECLARES_METHOD → notification.listeners.ChallengesReminderDecorator._make (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator — DECLARES_METHOD → notification.listeners.ChallengesReminderDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator — DECLARES_METHOD → notification.listeners.ChallengesReminderDecorator.getType (Runtime class dictionary)
- notification.listeners.ChallengesReminderDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.ChallengesStartDecorator — DECLARES_METHOD → notification.listeners.ChallengesStartDecorator._ChallengesStartDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator — DECLARES_METHOD → notification.listeners.ChallengesStartDecorator._getButtonState (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator — DECLARES_METHOD → notification.listeners.ChallengesStartDecorator._make (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator — DECLARES_METHOD → notification.listeners.ChallengesStartDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator — DECLARES_METHOD → notification.listeners.ChallengesStartDecorator.getGroup (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator — DECLARES_METHOD → notification.listeners.ChallengesStartDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator — DECLARES_METHOD → notification.listeners.ChallengesStartDecorator.getType (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator — DECLARES_METHOD → notification.listeners.ChallengesStartDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.ChallengesStartDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.ClanAppActionDecorator — DECLARES_METHOD → notification.listeners.ClanAppActionDecorator._getName (Runtime class dictionary)
- notification.listeners.ClanAppActionDecorator — DECLARES_METHOD → notification.listeners.ClanAppActionDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanAppActionDecorator — INHERITS → notification.decorators._ClassBaseActionDecorator (Runtime class __bases__)
- notification.listeners.ClanAppsDecorator — DECLARES_METHOD → notification.listeners.ClanAppsDecorator._getFormatter (Runtime class dictionary)
- notification.listeners.ClanAppsDecorator — DECLARES_METHOD → notification.listeners.ClanAppsDecorator._getTemplateId (Runtime class dictionary)
- notification.listeners.ClanAppsDecorator — DECLARES_METHOD → notification.listeners.ClanAppsDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanAppsDecorator — INHERITS → notification.decorators._ClanMultiDecorator (Runtime class __bases__)
- notification.listeners.ClanInvitesActionDecorator — DECLARES_METHOD → notification.listeners.ClanInvitesActionDecorator._getName (Runtime class dictionary)
- notification.listeners.ClanInvitesActionDecorator — DECLARES_METHOD → notification.listeners.ClanInvitesActionDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanInvitesActionDecorator — DECLARES_METHOD → notification.listeners.ClanInvitesActionDecorator.setUserName (Runtime class dictionary)
- notification.listeners.ClanInvitesActionDecorator — DECLARES_METHOD → notification.listeners.ClanInvitesActionDecorator.update (Runtime class dictionary)
- notification.listeners.ClanInvitesActionDecorator — INHERITS → notification.decorators._ClassBaseActionDecorator (Runtime class __bases__)
- notification.listeners.ClanInvitesDecorator — DECLARES_METHOD → notification.listeners.ClanInvitesDecorator._getFormatter (Runtime class dictionary)
- notification.listeners.ClanInvitesDecorator — DECLARES_METHOD → notification.listeners.ClanInvitesDecorator._getTemplateId (Runtime class dictionary)
- notification.listeners.ClanInvitesDecorator — DECLARES_METHOD → notification.listeners.ClanInvitesDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanInvitesDecorator — INHERITS → notification.decorators._ClanMultiDecorator (Runtime class __bases__)
- notification.listeners.ClanListener — DECLARES_METHOD → notification.listeners.ClanListener.startClanListening (Runtime class dictionary)
- notification.listeners.ClanListener — DECLARES_METHOD → notification.listeners.ClanListener.stopClanListening (Runtime class dictionary)
- notification.listeners.ClanListener — INHERITS → gui.clans.interfaces.IClanListener (Runtime class __bases__)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator._getButtonsStates (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator._getDefState (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator._getFormatter (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator._getTemplateId (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator._getText (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator.getAccountID (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator.getApplicationID (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator.getUserName (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator.setClanEnterCooldown (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — DECLARES_METHOD → notification.listeners.ClanSingleAppDecorator.setUserName (Runtime class dictionary)
- notification.listeners.ClanSingleAppDecorator — INHERITS → notification.decorators._ClanSingleDecorator (Runtime class __bases__)
- notification.listeners.ClanSingleInviteDecorator — DECLARES_METHOD → notification.listeners.ClanSingleInviteDecorator._ClanSingleInviteDecorator__isInClanEnterCooldown (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator — DECLARES_METHOD → notification.listeners.ClanSingleInviteDecorator._getButtonsStates (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator — DECLARES_METHOD → notification.listeners.ClanSingleInviteDecorator._getDefState (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator — DECLARES_METHOD → notification.listeners.ClanSingleInviteDecorator._getFormatter (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator — DECLARES_METHOD → notification.listeners.ClanSingleInviteDecorator._getTemplateId (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator — DECLARES_METHOD → notification.listeners.ClanSingleInviteDecorator._getText (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator — DECLARES_METHOD → notification.listeners.ClanSingleInviteDecorator.getClanAbbrev (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator — DECLARES_METHOD → notification.listeners.ClanSingleInviteDecorator.getClanID (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator — DECLARES_METHOD → notification.listeners.ClanSingleInviteDecorator.getInviteID (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator — DECLARES_METHOD → notification.listeners.ClanSingleInviteDecorator.getType (Runtime class dictionary)
- notification.listeners.ClanSingleInviteDecorator — INHERITS → notification.decorators._ClanSingleDecorator (Runtime class __bases__)
- notification.listeners.CoinsNotificationLogger — DECLARES_METHOD → notification.listeners.CoinsNotificationLogger.handleClickAction (Runtime class dictionary)
- notification.listeners.CoinsNotificationLogger — DECLARES_METHOD → notification.listeners.CoinsNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- notification.listeners.CoinsNotificationLogger — INHERITS → uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- notification.listeners.CollectionCustomMessageDecorator — DECLARES_METHOD → notification.listeners.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.CollectionCustomMessageDecorator — DECLARES_METHOD → notification.listeners.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.CollectionCustomMessageDecorator — DECLARES_METHOD → notification.listeners.CollectionCustomMessageDecorator.getGroup (Runtime class dictionary)
- notification.listeners.CollectionCustomMessageDecorator — DECLARES_METHOD → notification.listeners.CollectionCustomMessageDecorator.getType (Runtime class dictionary)
- notification.listeners.CollectionCustomMessageDecorator — INHERITS → notification.decorators.CollectionsLockButtonDecorator (Runtime class __bases__)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__onAvailabilityChanged (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__onCollectionStartEvent (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__onCollectionsEvent (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__onCollectionsRenewEvent (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__onCollectionsUpdatedEntryEvent (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__onEventNotification (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__pushCollectionsCustomMessage (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__pushDisabled (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__pushEnabled (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__pushStarted (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._CollectionsListener__tryNotify (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener._getEvents (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener.start (Runtime class dictionary)
- notification.listeners.CollectionsListener — DECLARES_METHOD → notification.listeners.CollectionsListener.stop (Runtime class dictionary)
- notification.listeners.CollectionsListener — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- notification.listeners.CollectionsListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.CollectionsLockButtonDecorator — DECLARES_METHOD → notification.listeners.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__update (Runtime class dictionary)
- notification.listeners.CollectionsLockButtonDecorator — DECLARES_METHOD → notification.listeners.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.CollectionsLockButtonDecorator — DECLARES_METHOD → notification.listeners.CollectionsLockButtonDecorator._make (Runtime class dictionary)
- notification.listeners.CollectionsLockButtonDecorator — DECLARES_METHOD → notification.listeners.CollectionsLockButtonDecorator.clear (Runtime class dictionary)
- notification.listeners.CollectionsLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.CollectorVehicleConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- notification.listeners.EasyTankEquipStateListener — DECLARES_METHOD → notification.listeners.EasyTankEquipStateListener._EasyTankEquipStateListener__checkLastState (Runtime class dictionary)
- notification.listeners.EasyTankEquipStateListener — DECLARES_METHOD → notification.listeners.EasyTankEquipStateListener._EasyTankEquipStateListener__pushPause (Runtime class dictionary)
- notification.listeners.EasyTankEquipStateListener — DECLARES_METHOD → notification.listeners.EasyTankEquipStateListener._EasyTankEquipStateListener__pushPauseFinished (Runtime class dictionary)
- notification.listeners.EasyTankEquipStateListener — DECLARES_METHOD → notification.listeners.EasyTankEquipStateListener.start (Runtime class dictionary)
- notification.listeners.EasyTankEquipStateListener — DECLARES_METHOD → notification.listeners.EasyTankEquipStateListener.stop (Runtime class dictionary)
- notification.listeners.EasyTankEquipStateListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.EmailConfirmationReminderListener — DECLARES_METHOD → notification.listeners.EmailConfirmationReminderListener._EmailConfirmationReminderListener__removeNotify (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderListener — DECLARES_METHOD → notification.listeners.EmailConfirmationReminderListener._EmailConfirmationReminderListener__tryNotify (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderListener — DECLARES_METHOD → notification.listeners.EmailConfirmationReminderListener._createDecorator (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderListener — DECLARES_METHOD → notification.listeners.EmailConfirmationReminderListener.start (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderListener — DECLARES_METHOD → notification.listeners.EmailConfirmationReminderListener.stop (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.EmailConfirmationReminderMessageDecorator — DECLARES_METHOD → notification.listeners.EmailConfirmationReminderMessageDecorator.getGroup (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderMessageDecorator — DECLARES_METHOD → notification.listeners.EmailConfirmationReminderMessageDecorator.getType (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderMessageDecorator — DECLARES_METHOD → notification.listeners.EmailConfirmationReminderMessageDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.EmailConfirmationReminderMessageDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.EventsHandler — DECLARES_METHOD → notification.listeners.EventsHandler._getCallbacks (Runtime class dictionary)
- notification.listeners.EventsHandler — DECLARES_METHOD → notification.listeners.EventsHandler._getEvents (Runtime class dictionary)
- notification.listeners.EventsHandler — DECLARES_METHOD → notification.listeners.EventsHandler._getListeners (Runtime class dictionary)
- notification.listeners.EventsHandler — DECLARES_METHOD → notification.listeners.EventsHandler._getRestrictions (Runtime class dictionary)
- notification.listeners.EventsHandler — DECLARES_METHOD → notification.listeners.EventsHandler._subscribe (Runtime class dictionary)
- notification.listeners.EventsHandler — DECLARES_METHOD → notification.listeners.EventsHandler._unsubscribe (Runtime class dictionary)
- notification.listeners.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.ExchangeRateDiscountDecorator — DECLARES_METHOD → notification.listeners.ExchangeRateDiscountDecorator.getGroup (Runtime class dictionary)
- notification.listeners.ExchangeRateDiscountDecorator — DECLARES_METHOD → notification.listeners.ExchangeRateDiscountDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.ExchangeRateDiscountDecorator — DECLARES_METHOD → notification.listeners.ExchangeRateDiscountDecorator.getType (Runtime class dictionary)
- notification.listeners.ExchangeRateDiscountDecorator — DECLARES_METHOD → notification.listeners.ExchangeRateDiscountDecorator.isPinned (Runtime class dictionary)
- notification.listeners.ExchangeRateDiscountDecorator — DECLARES_METHOD → notification.listeners.ExchangeRateDiscountDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.ExchangeRateDiscountDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.ExchangeRateShowFormat — INHERITS → enum.Enum (Runtime class __bases__)
- notification.listeners.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.listeners.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__update (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.listeners.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.listeners.FreeXPVehicleObtainedDecorator._getEvents (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.listeners.FreeXPVehicleObtainedDecorator._make (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.listeners.FreeXPVehicleObtainedDecorator.getGroup (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.listeners.FreeXPVehicleObtainedDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.listeners.FreeXPVehicleObtainedDecorator.getType (Runtime class dictionary)
- notification.listeners.FreeXPVehicleObtainedDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.FreeXpReserveSwitcherListener — DECLARES_METHOD → notification.listeners.FreeXpReserveSwitcherListener._FreeXpReserveSwitcherListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.FreeXpReserveSwitcherListener — DECLARES_METHOD → notification.listeners.FreeXpReserveSwitcherListener.start (Runtime class dictionary)
- notification.listeners.FreeXpReserveSwitcherListener — DECLARES_METHOD → notification.listeners.FreeXpReserveSwitcherListener.stop (Runtime class dictionary)
- notification.listeners.FreeXpReserveSwitcherListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.FreeXpVehicleListener — DECLARES_METHOD → notification.listeners.FreeXpVehicleListener._FreeXpVehicleListener__tryNotify (Runtime class dictionary)
- notification.listeners.FreeXpVehicleListener — DECLARES_METHOD → notification.listeners.FreeXpVehicleListener.start (Runtime class dictionary)
- notification.listeners.FreeXpVehicleListener — DECLARES_METHOD → notification.listeners.FreeXpVehicleListener.stop (Runtime class dictionary)
- notification.listeners.FreeXpVehicleListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.FriendshipRequestDecorator — DECLARES_METHOD → notification.listeners.FriendshipRequestDecorator._make (Runtime class dictionary)
- notification.listeners.FriendshipRequestDecorator — DECLARES_METHOD → notification.listeners.FriendshipRequestDecorator.getGroup (Runtime class dictionary)
- notification.listeners.FriendshipRequestDecorator — DECLARES_METHOD → notification.listeners.FriendshipRequestDecorator.getOrder (Runtime class dictionary)
- notification.listeners.FriendshipRequestDecorator — DECLARES_METHOD → notification.listeners.FriendshipRequestDecorator.getType (Runtime class dictionary)
- notification.listeners.FriendshipRequestDecorator — DECLARES_METHOD → notification.listeners.FriendshipRequestDecorator.update (Runtime class dictionary)
- notification.listeners.FriendshipRequestDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.FriendshipRqsListener — DECLARES_METHOD → notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onFriendshipRequestsAdded (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener — DECLARES_METHOD → notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onFriendshipRequestsUpdated (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener — DECLARES_METHOD → notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onPluginDisconnected (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener — DECLARES_METHOD → notification.listeners.FriendshipRqsListener._FriendshipRqsListener__me_onUserActionReceived (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener — DECLARES_METHOD → notification.listeners.FriendshipRqsListener._FriendshipRqsListener__setRequest (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener — DECLARES_METHOD → notification.listeners.FriendshipRqsListener._FriendshipRqsListener__updateRequest (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener — DECLARES_METHOD → notification.listeners.FriendshipRqsListener._FriendshipRqsListener__updateRequests (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener — DECLARES_METHOD → notification.listeners.FriendshipRqsListener.start (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener — DECLARES_METHOD → notification.listeners.FriendshipRqsListener.stop (Runtime class dictionary)
- notification.listeners.FriendshipRqsListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.listeners.GetClanInfoCtx — DECLARES_METHOD → notification.listeners.GetClanInfoCtx.getDataObj (Runtime class dictionary)
- notification.listeners.GetClanInfoCtx — DECLARES_METHOD → notification.listeners.GetClanInfoCtx.getDefDataObj (Runtime class dictionary)
- notification.listeners.GetClanInfoCtx — DECLARES_METHOD → notification.listeners.GetClanInfoCtx.isCaching (Runtime class dictionary)
- notification.listeners.GetClanInfoCtx — INHERITS → gui.wgcg.clan.contexts.AccountsInfoCtx (Runtime class __bases__)
- notification.listeners.GoldExchangeRatesDiscountsListener — DECLARES_PROPERTY → notification.listeners.GoldExchangeRatesDiscountsListener._discountTypeName (Runtime property descriptor)
- notification.listeners.GoldExchangeRatesDiscountsListener — INHERITS → notification.listeners.BaseExchangeRateWithDiscountsListener (Runtime class __bases__)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.attachCursor (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.changeSpace (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.createBattle (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.createLobby (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.destroyBattle (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.destroyLobby (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.detachCursor (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.fini (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.getApp (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.getAppStateID (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.getDefBattleApp (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.getSpaceID (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.getWaitingWorker (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.handleKey (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.init (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.showLobby (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.switchAccountEntity (Runtime class dictionary)
- notification.listeners.IAppLoader — DECLARES_METHOD → notification.listeners.IAppLoader.syncCursor (Runtime class dictionary)
- notification.listeners.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.fini (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.init (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isActive (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isEnabled (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isFinished (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isPaused (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_METHOD → notification.listeners.IBattleMattersController.showAwardView (Runtime class dictionary)
- notification.listeners.IBattleMattersController — DECLARES_PROPERTY → notification.listeners.IBattleMattersController.progressWatcher (Runtime property descriptor)
- notification.listeners.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.activateChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getChapterConfig (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getChapterIDs (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getChapterIndex (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getChapterState (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getFreePoints (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getLevelPoints (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getLevelProgression (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getRewardLogic (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getRewardTypes (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getSeasonID (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getSeasonNum (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getSingleAward (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getState (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getStylesConfig (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.hasExtra (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isActive (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isBought (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isChapterActive (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isChapterExists (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isCompleted (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isDisabled (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isEnabled (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isExtraChapter (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isFinalLevel (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isHoliday (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isPaused (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isRareLevel (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isValidBattleType (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isVisible (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.takeAllRewards (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- notification.listeners.IBattlePassController — DECLARES_METHOD → notification.listeners.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- notification.listeners.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.activateChallenge (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.availableChallenges (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.getChallenge (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.getChallengeProgress (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.getSortedChallenges (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.iterChallenges (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.restartChallenge (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_METHOD → notification.listeners.IChallengesController.surrenderChallenge (Runtime class dictionary)
- notification.listeners.IChallengesController — DECLARES_PROPERTY → notification.listeners.IChallengesController.activeChallengeID (Runtime property descriptor)
- notification.listeners.IChallengesController — DECLARES_PROPERTY → notification.listeners.IChallengesController.isEnabled (Runtime property descriptor)
- notification.listeners.IChallengesController — DECLARES_PROPERTY → notification.listeners.IChallengesController.systemConfig (Runtime property descriptor)
- notification.listeners.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getCollection (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getCollections (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_METHOD → notification.listeners.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- notification.listeners.ICollectionsSystemController — DECLARES_PROPERTY → notification.listeners.ICollectionsSystemController.cache (Runtime property descriptor)
- notification.listeners.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IEasyTankEquipController — DECLARES_METHOD → notification.listeners.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- notification.listeners.IEasyTankEquipController — DECLARES_PROPERTY → notification.listeners.IEasyTankEquipController.config (Runtime property descriptor)
- notification.listeners.IEasyTankEquipController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.clear (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.fini (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getActionEntities (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getActions (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getActiveQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getAffectedAction (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getAllEvents (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getAllQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getBattleQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getBoosterAction (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getCompensation (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getCurrentEvents (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getDailyQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getEconomicsAction (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getEvents (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getFutureEvents (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getGroups (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getHiddenQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getItemAction (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getMotiveQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getPersonalMissions (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getPremiumQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getProgressiveReward (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getQuestByID (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getRankedQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getRentAction (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.init (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.start (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.stop (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_METHOD → notification.listeners.IEventsCache.update (Runtime class dictionary)
- notification.listeners.IEventsCache — DECLARES_PROPERTY → notification.listeners.IEventsCache.dailyQuests (Runtime property descriptor)
- notification.listeners.IEventsCache — DECLARES_PROPERTY → notification.listeners.IEventsCache.isStarted (Runtime property descriptor)
- notification.listeners.IEventsCache — DECLARES_PROPERTY → notification.listeners.IEventsCache.prefetcher (Runtime property descriptor)
- notification.listeners.IEventsCache — DECLARES_PROPERTY → notification.listeners.IEventsCache.questsProgress (Runtime property descriptor)
- notification.listeners.IEventsCache — DECLARES_PROPERTY → notification.listeners.IEventsCache.waitForSync (Runtime property descriptor)
- notification.listeners.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.IEventsNotificationsController — DECLARES_METHOD → notification.listeners.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- notification.listeners.IEventsNotificationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → notification.listeners.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- notification.listeners.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → notification.listeners.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- notification.listeners.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → notification.listeners.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- notification.listeners.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → notification.listeners.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- notification.listeners.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IGameSessionController — DECLARES_METHOD → notification.listeners.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- notification.listeners.IGameSessionController — DECLARES_METHOD → notification.listeners.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- notification.listeners.IGameSessionController — DECLARES_METHOD → notification.listeners.IGameSessionController.getKickAtTime (Runtime class dictionary)
- notification.listeners.IGameSessionController — DECLARES_METHOD → notification.listeners.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- notification.listeners.IGameSessionController — DECLARES_METHOD → notification.listeners.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- notification.listeners.IGameSessionController — DECLARES_METHOD → notification.listeners.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- notification.listeners.IGameSessionController — DECLARES_METHOD → notification.listeners.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.battlesCount (Runtime property descriptor)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.isAdult (Runtime property descriptor)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.isParentControlActive (Runtime property descriptor)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.lastBanMsg (Runtime property descriptor)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.sessionDuration (Runtime property descriptor)
- notification.listeners.IGameSessionController — DECLARES_PROPERTY → notification.listeners.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- notification.listeners.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IGlobalListener — DECLARES_METHOD → notification.listeners.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- notification.listeners.IGlobalListener — DECLARES_METHOD → notification.listeners.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- notification.listeners.IGlobalListener — DECLARES_METHOD → notification.listeners.IGlobalListener.startGlobalListening (Runtime class dictionary)
- notification.listeners.IGlobalListener — DECLARES_METHOD → notification.listeners.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- notification.listeners.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- notification.listeners.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- notification.listeners.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- notification.listeners.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- notification.listeners.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.clear (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.fini (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getDemountKit (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getDemountKits (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getDiscount (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getDiscounts (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getGoodie (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- notification.listeners.IGoodiesCache — DECLARES_METHOD → notification.listeners.IGoodiesCache.init (Runtime class dictionary)
- notification.listeners.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- notification.listeners.IItemsCache — DECLARES_METHOD → notification.listeners.IItemsCache.fini (Runtime class dictionary)
- notification.listeners.IItemsCache — DECLARES_METHOD → notification.listeners.IItemsCache.init (Runtime class dictionary)
- notification.listeners.IItemsCache — DECLARES_METHOD → notification.listeners.IItemsCache.onDisconnected (Runtime class dictionary)
- notification.listeners.IItemsCache — DECLARES_METHOD → notification.listeners.IItemsCache.update (Runtime class dictionary)
- notification.listeners.IItemsCache — DECLARES_PROPERTY → notification.listeners.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- notification.listeners.IItemsCache — DECLARES_PROPERTY → notification.listeners.IItemsCache.items (Runtime property descriptor)
- notification.listeners.IItemsCache — DECLARES_PROPERTY → notification.listeners.IItemsCache.waitForSync (Runtime property descriptor)
- notification.listeners.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- notification.listeners.ILimitedUIController — DECLARES_METHOD → notification.listeners.ILimitedUIController.completeAllRules (Runtime class dictionary)
- notification.listeners.ILimitedUIController — DECLARES_METHOD → notification.listeners.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- notification.listeners.ILimitedUIController — DECLARES_METHOD → notification.listeners.ILimitedUIController.completeRule (Runtime class dictionary)
- notification.listeners.ILimitedUIController — DECLARES_METHOD → notification.listeners.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- notification.listeners.ILimitedUIController — DECLARES_METHOD → notification.listeners.ILimitedUIController.startObserve (Runtime class dictionary)
- notification.listeners.ILimitedUIController — DECLARES_METHOD → notification.listeners.ILimitedUIController.startObserves (Runtime class dictionary)
- notification.listeners.ILimitedUIController — DECLARES_METHOD → notification.listeners.ILimitedUIController.stopObserve (Runtime class dictionary)
- notification.listeners.ILimitedUIController — DECLARES_METHOD → notification.listeners.ILimitedUIController.stopObserves (Runtime class dictionary)
- notification.listeners.ILimitedUIController — DECLARES_PROPERTY → notification.listeners.ILimitedUIController.configVersion (Runtime property descriptor)
- notification.listeners.ILimitedUIController — DECLARES_PROPERTY → notification.listeners.ILimitedUIController.isEnabled (Runtime property descriptor)
- notification.listeners.ILimitedUIController — DECLARES_PROPERTY → notification.listeners.ILimitedUIController.isInited (Runtime property descriptor)
- notification.listeners.ILimitedUIController — DECLARES_PROPERTY → notification.listeners.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- notification.listeners.ILimitedUIController — DECLARES_PROPERTY → notification.listeners.ILimitedUIController.version (Runtime property descriptor)
- notification.listeners.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.clear (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.getBattlesCount (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.getCredentials (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.getGuiCtx (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.getPeripheryName (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.getRegionCode (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.getServerSettings (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.isAccountComplete (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.setAccountComplete (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.setCredentials (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.setServerSettings (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.update (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_METHOD → notification.listeners.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- notification.listeners.ILobbyContext — DECLARES_PROPERTY → notification.listeners.ILobbyContext.collectUiStats (Runtime property descriptor)
- notification.listeners.ILobbyContext — DECLARES_PROPERTY → notification.listeners.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- notification.listeners.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.clearPreferences (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.clearToken2Preference (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.fini (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.getPreference (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.getWgcPublication (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.init (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.initiateLogin (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.initiateRelogin (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.stopWgc (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.tryWgcLogin (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_METHOD → notification.listeners.ILoginManager.writePreferences (Runtime class dictionary)
- notification.listeners.ILoginManager — DECLARES_PROPERTY → notification.listeners.ILoginManager.isWgcSteam (Runtime property descriptor)
- notification.listeners.ILoginManager — DECLARES_PROPERTY → notification.listeners.ILoginManager.servers (Runtime property descriptor)
- notification.listeners.ILoginManager — DECLARES_PROPERTY → notification.listeners.ILoginManager.wgcAvailable (Runtime property descriptor)
- notification.listeners.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getBox (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getSetting (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.isActive (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.setSetting (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_METHOD → notification.listeners.ILootBoxSystemController.useStats (Runtime class dictionary)
- notification.listeners.ILootBoxSystemController — DECLARES_PROPERTY → notification.listeners.ILootBoxSystemController.eventNames (Runtime property descriptor)
- notification.listeners.ILootBoxSystemController — DECLARES_PROPERTY → notification.listeners.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- notification.listeners.ILootBoxSystemController — DECLARES_PROPERTY → notification.listeners.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- notification.listeners.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.INotificationWindowController — DECLARES_METHOD → notification.listeners.INotificationWindowController.append (Runtime class dictionary)
- notification.listeners.INotificationWindowController — DECLARES_METHOD → notification.listeners.INotificationWindowController.clear (Runtime class dictionary)
- notification.listeners.INotificationWindowController — DECLARES_METHOD → notification.listeners.INotificationWindowController.hasLock (Runtime class dictionary)
- notification.listeners.INotificationWindowController — DECLARES_METHOD → notification.listeners.INotificationWindowController.hasWindow (Runtime class dictionary)
- notification.listeners.INotificationWindowController — DECLARES_METHOD → notification.listeners.INotificationWindowController.isEnabled (Runtime class dictionary)
- notification.listeners.INotificationWindowController — DECLARES_METHOD → notification.listeners.INotificationWindowController.isExecuting (Runtime class dictionary)
- notification.listeners.INotificationWindowController — DECLARES_METHOD → notification.listeners.INotificationWindowController.lock (Runtime class dictionary)
- notification.listeners.INotificationWindowController — DECLARES_METHOD → notification.listeners.INotificationWindowController.postponeActive (Runtime class dictionary)
- notification.listeners.INotificationWindowController — DECLARES_METHOD → notification.listeners.INotificationWindowController.releasePostponed (Runtime class dictionary)
- notification.listeners.INotificationWindowController — DECLARES_METHOD → notification.listeners.INotificationWindowController.unlock (Runtime class dictionary)
- notification.listeners.INotificationWindowController — DECLARES_PROPERTY → notification.listeners.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- notification.listeners.INotificationWindowController — DECLARES_PROPERTY → notification.listeners.INotificationWindowController.postponedCount (Runtime property descriptor)
- notification.listeners.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.ISeniorityAwardsController — DECLARES_METHOD → notification.listeners.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController — DECLARES_METHOD → notification.listeners.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController — DECLARES_METHOD → notification.listeners.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController — DECLARES_METHOD → notification.listeners.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController — DECLARES_METHOD → notification.listeners.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController — DECLARES_METHOD → notification.listeners.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController — DECLARES_METHOD → notification.listeners.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController — DECLARES_METHOD → notification.listeners.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController — DECLARES_METHOD → notification.listeners.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController — DECLARES_METHOD → notification.listeners.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.config (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — DECLARES_PROPERTY → notification.listeners.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- notification.listeners.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.clear (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.delSettings (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.fini (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.getSectionSettings (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.getSetting (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.getVersion (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.init (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.isSynced (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.setSectionSettings (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.setSettings (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.setVersion (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_METHOD → notification.listeners.ISettingsCache.update (Runtime class dictionary)
- notification.listeners.ISettingsCache — DECLARES_PROPERTY → notification.listeners.ISettingsCache.settings (Runtime property descriptor)
- notification.listeners.ISettingsCache — DECLARES_PROPERTY → notification.listeners.ISettingsCache.waitForSync (Runtime property descriptor)
- notification.listeners.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.ISteamCompletionController — DECLARES_METHOD → notification.listeners.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- notification.listeners.ISteamCompletionController — DECLARES_METHOD → notification.listeners.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- notification.listeners.ISteamCompletionController — DECLARES_PROPERTY → notification.listeners.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- notification.listeners.ISteamCompletionController — DECLARES_PROPERTY → notification.listeners.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- notification.listeners.ISteamCompletionController — DECLARES_PROPERTY → notification.listeners.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- notification.listeners.ISteamCompletionController — DECLARES_PROPERTY → notification.listeners.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- notification.listeners.ISteamCompletionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IWGNPSteamAccRequestController — DECLARES_METHOD → notification.listeners.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- notification.listeners.IWGNPSteamAccRequestController — DECLARES_METHOD → notification.listeners.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- notification.listeners.IWGNPSteamAccRequestController — DECLARES_METHOD → notification.listeners.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- notification.listeners.IWGNPSteamAccRequestController — DECLARES_PROPERTY → notification.listeners.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- notification.listeners.IWGNPSteamAccRequestController — DECLARES_PROPERTY → notification.listeners.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- notification.listeners.IWGNPSteamAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.getQuestIdx (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.getQuestType (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.isEnabled (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.isFinished (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.isModeAvailable (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.isPromoEnabled (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.isWinbackQuest (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_METHOD → notification.listeners.IWinbackController.parseOfferToken (Runtime class dictionary)
- notification.listeners.IWinbackController — DECLARES_PROPERTY → notification.listeners.IWinbackController.winbackConfig (Runtime property descriptor)
- notification.listeners.IWinbackController — DECLARES_PROPERTY → notification.listeners.IWinbackController.winbackPromoURL (Runtime property descriptor)
- notification.listeners.IWinbackController — DECLARES_PROPERTY → notification.listeners.IWinbackController.winbackQuests (Runtime property descriptor)
- notification.listeners.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__addNotification (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__addNotifier (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__clearNotifiers (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__getTimeToStart (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__isFinishNotificationActive (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__isNotificationNeeded (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__onEventNotification (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__onNotifierUpdate (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__removeNotifier (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__setNotificationShown (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener._IntegratedAuctionListener__tryNotify (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener.start (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — DECLARES_METHOD → notification.listeners.IntegratedAuctionListener.stop (Runtime class dictionary)
- notification.listeners.IntegratedAuctionListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.IntegratedAuctionStageFinishDecorator — DECLARES_METHOD → notification.listeners.IntegratedAuctionStageFinishDecorator._makeEntity (Runtime class dictionary)
- notification.listeners.IntegratedAuctionStageFinishDecorator — DECLARES_METHOD → notification.listeners.IntegratedAuctionStageFinishDecorator.getType (Runtime class dictionary)
- notification.listeners.IntegratedAuctionStageFinishDecorator — INHERITS → notification.decorators.IntegratedAuctionDecorator (Runtime class __bases__)
- notification.listeners.IntegratedAuctionStageStartDecorator — DECLARES_METHOD → notification.listeners.IntegratedAuctionStageStartDecorator._makeEntity (Runtime class dictionary)
- notification.listeners.IntegratedAuctionStageStartDecorator — DECLARES_METHOD → notification.listeners.IntegratedAuctionStageStartDecorator.getType (Runtime class dictionary)
- notification.listeners.IntegratedAuctionStageStartDecorator — INHERITS → notification.decorators.IntegratedAuctionDecorator (Runtime class __bases__)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator._getBtnState (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator._getButtonType (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator._getLockAliases (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator._make (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator._onDequeued (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator._onEqueued (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator._updateButtons (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator._updateButtonsState (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator._viewLoaded (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator.clear (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — DECLARES_METHOD → notification.listeners.LockButtonMessageDecorator.update (Runtime class dictionary)
- notification.listeners.LockButtonMessageDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.LootBoxSystemDecorator — DECLARES_METHOD → notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator — DECLARES_METHOD → notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator — DECLARES_METHOD → notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__update (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator — DECLARES_METHOD → notification.listeners.LootBoxSystemDecorator._LootBoxSystemDecorator__updateEntityButtons (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator — DECLARES_METHOD → notification.listeners.LootBoxSystemDecorator._getEvents (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator — DECLARES_METHOD → notification.listeners.LootBoxSystemDecorator._make (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator — DECLARES_METHOD → notification.listeners.LootBoxSystemDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator — DECLARES_METHOD → notification.listeners.LootBoxSystemDecorator.getType (Runtime class dictionary)
- notification.listeners.LootBoxSystemDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.LootBoxSystemListener — DECLARES_METHOD → notification.listeners.LootBoxSystemListener._LootBoxSystemListener__onAvailabilityChanged (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener — DECLARES_METHOD → notification.listeners.LootBoxSystemListener._LootBoxSystemListener__onStatusChanged (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener — DECLARES_METHOD → notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushFinished (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener — DECLARES_METHOD → notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushLootBoxesDisabled (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener — DECLARES_METHOD → notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushLootBoxesEnabled (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener — DECLARES_METHOD → notification.listeners.LootBoxSystemListener._LootBoxSystemListener__pushStarted (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener — DECLARES_METHOD → notification.listeners.LootBoxSystemListener._LootBoxSystemListener__tryNotify (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener — DECLARES_METHOD → notification.listeners.LootBoxSystemListener.start (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener — DECLARES_METHOD → notification.listeners.LootBoxSystemListener.stop (Runtime class dictionary)
- notification.listeners.LootBoxSystemListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.LowPriorityDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.MapboxButtonDecorator — DECLARES_METHOD → notification.listeners.MapboxButtonDecorator._MapboxButtonDecorator__update (Runtime class dictionary)
- notification.listeners.MapboxButtonDecorator — DECLARES_METHOD → notification.listeners.MapboxButtonDecorator._MapboxButtonDecorator__updateButtons (Runtime class dictionary)
- notification.listeners.MapboxButtonDecorator — DECLARES_METHOD → notification.listeners.MapboxButtonDecorator._make (Runtime class dictionary)
- notification.listeners.MapboxButtonDecorator — DECLARES_METHOD → notification.listeners.MapboxButtonDecorator.clear (Runtime class dictionary)
- notification.listeners.MapboxButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.MessageDecorator — DECLARES_METHOD → notification.listeners.MessageDecorator._make (Runtime class dictionary)
- notification.listeners.MessageDecorator — DECLARES_METHOD → notification.listeners.MessageDecorator.getGroup (Runtime class dictionary)
- notification.listeners.MessageDecorator — DECLARES_METHOD → notification.listeners.MessageDecorator.getOrder (Runtime class dictionary)
- notification.listeners.MessageDecorator — DECLARES_METHOD → notification.listeners.MessageDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.MessageDecorator — DECLARES_METHOD → notification.listeners.MessageDecorator.getType (Runtime class dictionary)
- notification.listeners.MessageDecorator — DECLARES_METHOD → notification.listeners.MessageDecorator.update (Runtime class dictionary)
- notification.listeners.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.MissingEventsDecorator — DECLARES_METHOD → notification.listeners.MissingEventsDecorator._make (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator — DECLARES_METHOD → notification.listeners.MissingEventsDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator — DECLARES_METHOD → notification.listeners.MissingEventsDecorator.getGroup (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator — DECLARES_METHOD → notification.listeners.MissingEventsDecorator.getType (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator — DECLARES_METHOD → notification.listeners.MissingEventsDecorator.isPinned (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator — DECLARES_METHOD → notification.listeners.MissingEventsDecorator.update (Runtime class dictionary)
- notification.listeners.MissingEventsDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.MissingEventsListener — DECLARES_METHOD → notification.listeners.MissingEventsListener._MissingEventsListener__onQueueUpdated (Runtime class dictionary)
- notification.listeners.MissingEventsListener — DECLARES_METHOD → notification.listeners.MissingEventsListener.start (Runtime class dictionary)
- notification.listeners.MissingEventsListener — DECLARES_METHOD → notification.listeners.MissingEventsListener.stop (Runtime class dictionary)
- notification.listeners.MissingEventsListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.NDQSwitcherListener — DECLARES_METHOD → notification.listeners.NDQSwitcherListener._NDQSwitcherListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.NDQSwitcherListener — DECLARES_METHOD → notification.listeners.NDQSwitcherListener.start (Runtime class dictionary)
- notification.listeners.NDQSwitcherListener — DECLARES_METHOD → notification.listeners.NDQSwitcherListener.stop (Runtime class dictionary)
- notification.listeners.NDQSwitcherListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.NotificationData — DECLARES_METHOD → notification.listeners.NotificationData._asdict (Runtime class dictionary)
- notification.listeners.NotificationData — DECLARES_METHOD → notification.listeners.NotificationData._make (Runtime class dictionary)
- notification.listeners.NotificationData — DECLARES_METHOD → notification.listeners.NotificationData._replace (Runtime class dictionary)
- notification.listeners.NotificationData — DECLARES_PROPERTY → notification.listeners.NotificationData.entity (Runtime property descriptor)
- notification.listeners.NotificationData — DECLARES_PROPERTY → notification.listeners.NotificationData.entityID (Runtime property descriptor)
- notification.listeners.NotificationData — DECLARES_PROPERTY → notification.listeners.NotificationData.priorityLevel (Runtime property descriptor)
- notification.listeners.NotificationData — DECLARES_PROPERTY → notification.listeners.NotificationData.savedData (Runtime property descriptor)
- notification.listeners.NotificationData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- notification.listeners.NotificationPathPart — INHERITS → __builtin__.str (Runtime class __bases__)
- notification.listeners.NotificationPathPart — INHERITS → enum.Enum (Runtime class __bases__)
- notification.listeners.NotificationPriorityLevel — DECLARES_METHOD → notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- notification.listeners.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.NotificationsListeners — DECLARES_METHOD → notification.listeners.NotificationsListeners.start (Runtime class dictionary)
- notification.listeners.NotificationsListeners — DECLARES_METHOD → notification.listeners.NotificationsListeners.stop (Runtime class dictionary)
- notification.listeners.NotificationsListeners — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.PERSONAL_EXCHANGE_RATES — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.PM3NotificationListener — DECLARES_METHOD → notification.listeners.PM3NotificationListener._PM3NotificationListener__allCampaignsSwitcherNotify (Runtime class dictionary)
- notification.listeners.PM3NotificationListener — DECLARES_METHOD → notification.listeners.PM3NotificationListener._PM3NotificationListener__campaignSwitcherNotify (Runtime class dictionary)
- notification.listeners.PM3NotificationListener — DECLARES_METHOD → notification.listeners.PM3NotificationListener._PM3NotificationListener__getCampaignName (Runtime class dictionary)
- notification.listeners.PM3NotificationListener — DECLARES_METHOD → notification.listeners.PM3NotificationListener._PM3NotificationListener__missionSwitcherNotify (Runtime class dictionary)
- notification.listeners.PM3NotificationListener — DECLARES_METHOD → notification.listeners.PM3NotificationListener._PM3NotificationListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.PM3NotificationListener — DECLARES_METHOD → notification.listeners.PM3NotificationListener._PM3NotificationListener__onSettingsCacheSynced (Runtime class dictionary)
- notification.listeners.PM3NotificationListener — DECLARES_METHOD → notification.listeners.PM3NotificationListener._PM3NotificationListener__operationSwitcherNotify (Runtime class dictionary)
- notification.listeners.PM3NotificationListener — DECLARES_METHOD → notification.listeners.PM3NotificationListener._PM3NotificationListener__pushMessage (Runtime class dictionary)
- notification.listeners.PM3NotificationListener — DECLARES_METHOD → notification.listeners.PM3NotificationListener.start (Runtime class dictionary)
- notification.listeners.PM3NotificationListener — DECLARES_METHOD → notification.listeners.PM3NotificationListener.stop (Runtime class dictionary)
- notification.listeners.PM3NotificationListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.PM3QuestDecorator — DECLARES_METHOD → notification.listeners.PM3QuestDecorator._PM3QuestDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator — DECLARES_METHOD → notification.listeners.PM3QuestDecorator._getBtnState (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator — DECLARES_METHOD → notification.listeners.PM3QuestDecorator._getButtonType (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator — DECLARES_METHOD → notification.listeners.PM3QuestDecorator._updateButtonsState (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator — DECLARES_METHOD → notification.listeners.PM3QuestDecorator.clear (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator — DECLARES_METHOD → notification.listeners.PM3QuestDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.PM3QuestDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.PM4QuestDecorator — INHERITS → notification.decorators.PM3QuestDecorator (Runtime class __bases__)
- notification.listeners.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- notification.listeners.PM_SWITCHES — INHERITS → potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- notification.listeners.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.PetSystemDecorator — DECLARES_METHOD → notification.listeners.PetSystemDecorator._PetSystemDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.PetSystemDecorator — DECLARES_METHOD → notification.listeners.PetSystemDecorator._changeHangarSpace (Runtime class dictionary)
- notification.listeners.PetSystemDecorator — DECLARES_METHOD → notification.listeners.PetSystemDecorator._make (Runtime class dictionary)
- notification.listeners.PetSystemDecorator — DECLARES_METHOD → notification.listeners.PetSystemDecorator._updateButtonsState (Runtime class dictionary)
- notification.listeners.PetSystemDecorator — DECLARES_METHOD → notification.listeners.PetSystemDecorator.clear (Runtime class dictionary)
- notification.listeners.PetSystemDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.PostProgressionDecorator — DECLARES_METHOD → notification.listeners.PostProgressionDecorator._make (Runtime class dictionary)
- notification.listeners.PostProgressionDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.PrbInviteDecorator — DECLARES_METHOD → notification.listeners.PrbInviteDecorator._make (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator — DECLARES_METHOD → notification.listeners.PrbInviteDecorator.clear (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator — DECLARES_METHOD → notification.listeners.PrbInviteDecorator.getGroup (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator — DECLARES_METHOD → notification.listeners.PrbInviteDecorator.getOrder (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator — DECLARES_METHOD → notification.listeners.PrbInviteDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator — DECLARES_METHOD → notification.listeners.PrbInviteDecorator.getType (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator — DECLARES_METHOD → notification.listeners.PrbInviteDecorator.update (Runtime class dictionary)
- notification.listeners.PrbInviteDecorator — DECLARES_PROPERTY → notification.listeners.PrbInviteDecorator.prbInvites (Runtime property descriptor)
- notification.listeners.PrbInviteDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener._PrbInvitesListener__addInvites (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener._PrbInvitesListener__onInventoryUpdated (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener._PrbInvitesListener__onInviteListInited (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener._PrbInvitesListener__onInviteListModified (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener._PrbInvitesListener__updateInvites (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener.onDequeued (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener.onEnqueued (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener.onPrbEntitySwitched (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener.onTeamStatesReceived (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener.onUnitFlagsChanged (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener.start (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_METHOD → notification.listeners.PrbInvitesListener.stop (Runtime class dictionary)
- notification.listeners.PrbInvitesListener — DECLARES_PROPERTY → notification.listeners.PrbInvitesListener.prbInvites (Runtime property descriptor)
- notification.listeners.PrbInvitesListener — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- notification.listeners.PrbInvitesListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.PrestigeFirstEntryDecorator — DECLARES_METHOD → notification.listeners.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.PrestigeFirstEntryDecorator — DECLARES_METHOD → notification.listeners.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.PrestigeFirstEntryDecorator — DECLARES_METHOD → notification.listeners.PrestigeFirstEntryDecorator.getType (Runtime class dictionary)
- notification.listeners.PrestigeFirstEntryDecorator — DECLARES_METHOD → notification.listeners.PrestigeFirstEntryDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.PrestigeFirstEntryDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.PrestigeListener — DECLARES_METHOD → notification.listeners.PrestigeListener._PrestigeListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.PrestigeListener — DECLARES_METHOD → notification.listeners.PrestigeListener._PrestigeListener__onVehicleBecomeElite (Runtime class dictionary)
- notification.listeners.PrestigeListener — DECLARES_METHOD → notification.listeners.PrestigeListener._PrestigeListener__tryNotify (Runtime class dictionary)
- notification.listeners.PrestigeListener — DECLARES_METHOD → notification.listeners.PrestigeListener.start (Runtime class dictionary)
- notification.listeners.PrestigeListener — DECLARES_METHOD → notification.listeners.PrestigeListener.stop (Runtime class dictionary)
- notification.listeners.PrestigeListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.PrestigeLvlUpDecorator — DECLARES_METHOD → notification.listeners.PrestigeLvlUpDecorator._PrestigeLvlUpDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.PrestigeLvlUpDecorator — DECLARES_METHOD → notification.listeners.PrestigeLvlUpDecorator._make (Runtime class dictionary)
- notification.listeners.PrestigeLvlUpDecorator — DECLARES_METHOD → notification.listeners.PrestigeLvlUpDecorator._updateButtonsState (Runtime class dictionary)
- notification.listeners.PrestigeLvlUpDecorator — DECLARES_METHOD → notification.listeners.PrestigeLvlUpDecorator.clear (Runtime class dictionary)
- notification.listeners.PrestigeLvlUpDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.listeners.ProgressiveRewardDecorator — DECLARES_METHOD → notification.listeners.ProgressiveRewardDecorator._make (Runtime class dictionary)
- notification.listeners.ProgressiveRewardDecorator — DECLARES_METHOD → notification.listeners.ProgressiveRewardDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.listeners.ProgressiveRewardDecorator — DECLARES_METHOD → notification.listeners.ProgressiveRewardDecorator.getGroup (Runtime class dictionary)
- notification.listeners.ProgressiveRewardDecorator — DECLARES_METHOD → notification.listeners.ProgressiveRewardDecorator.getType (Runtime class dictionary)
- notification.listeners.ProgressiveRewardDecorator — DECLARES_METHOD → notification.listeners.ProgressiveRewardDecorator.update (Runtime class dictionary)
- notification.listeners.ProgressiveRewardDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.ProgressiveRewardListener — DECLARES_METHOD → notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.ProgressiveRewardListener — DECLARES_METHOD → notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__update (Runtime class dictionary)
- notification.listeners.ProgressiveRewardListener — DECLARES_METHOD → notification.listeners.ProgressiveRewardListener._ProgressiveRewardListener__widgetWasShown (Runtime class dictionary)
- notification.listeners.ProgressiveRewardListener — DECLARES_METHOD → notification.listeners.ProgressiveRewardListener.start (Runtime class dictionary)
- notification.listeners.ProgressiveRewardListener — DECLARES_METHOD → notification.listeners.ProgressiveRewardListener.stop (Runtime class dictionary)
- notification.listeners.ProgressiveRewardListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.RecertificationFormStateListener — DECLARES_METHOD → notification.listeners.RecertificationFormStateListener._RecertificationFormStateListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.RecertificationFormStateListener — DECLARES_METHOD → notification.listeners.RecertificationFormStateListener._getState (Runtime class dictionary)
- notification.listeners.RecertificationFormStateListener — DECLARES_METHOD → notification.listeners.RecertificationFormStateListener.start (Runtime class dictionary)
- notification.listeners.RecertificationFormStateListener — DECLARES_METHOD → notification.listeners.RecertificationFormStateListener.stop (Runtime class dictionary)
- notification.listeners.RecertificationFormStateListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.RecruitReminderListener — DECLARES_METHOD → notification.listeners.RecruitReminderListener._RecruitReminderListener__onAccountSettingsChanging (Runtime class dictionary)
- notification.listeners.RecruitReminderListener — DECLARES_METHOD → notification.listeners.RecruitReminderListener._RecruitReminderListener__tryNotify (Runtime class dictionary)
- notification.listeners.RecruitReminderListener — DECLARES_METHOD → notification.listeners.RecruitReminderListener._cmpNotifications (Runtime class dictionary)
- notification.listeners.RecruitReminderListener — DECLARES_METHOD → notification.listeners.RecruitReminderListener._createDecorator (Runtime class dictionary)
- notification.listeners.RecruitReminderListener — DECLARES_METHOD → notification.listeners.RecruitReminderListener._createNotificationData (Runtime class dictionary)
- notification.listeners.RecruitReminderListener — DECLARES_METHOD → notification.listeners.RecruitReminderListener.start (Runtime class dictionary)
- notification.listeners.RecruitReminderListener — DECLARES_METHOD → notification.listeners.RecruitReminderListener.stop (Runtime class dictionary)
- notification.listeners.RecruitReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.RecruitReminderMessageDecorator — DECLARES_METHOD → notification.listeners.RecruitReminderMessageDecorator.getGroup (Runtime class dictionary)
- notification.listeners.RecruitReminderMessageDecorator — DECLARES_METHOD → notification.listeners.RecruitReminderMessageDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.RecruitReminderMessageDecorator — DECLARES_METHOD → notification.listeners.RecruitReminderMessageDecorator.getType (Runtime class dictionary)
- notification.listeners.RecruitReminderMessageDecorator — DECLARES_METHOD → notification.listeners.RecruitReminderMessageDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.RecruitReminderMessageDecorator — DECLARES_METHOD → notification.listeners.RecruitReminderMessageDecorator.update (Runtime class dictionary)
- notification.listeners.RecruitReminderMessageDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.RewardNotificationLogger — DECLARES_METHOD → notification.listeners.RewardNotificationLogger.handleClickAction (Runtime class dictionary)
- notification.listeners.RewardNotificationLogger — DECLARES_METHOD → notification.listeners.RewardNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- notification.listeners.RewardNotificationLogger — INHERITS → uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- notification.listeners.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.SYNC_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.listeners.SYSTEM_MESSAGES — DECLARES_METHOD → notification.listeners.SYSTEM_MESSAGES.all (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES — DECLARES_METHOD → notification.listeners.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES — DECLARES_METHOD → notification.listeners.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES — DECLARES_METHOD → notification.listeners.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES — DECLARES_METHOD → notification.listeners.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES — DECLARES_METHOD → notification.listeners.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES — DECLARES_METHOD → notification.listeners.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES — DECLARES_METHOD → notification.listeners.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES — DECLARES_METHOD → notification.listeners.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- notification.listeners.SYSTEM_MESSAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.SeniorityAwardsDecorator — DECLARES_METHOD → notification.listeners.SeniorityAwardsDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator — DECLARES_METHOD → notification.listeners.SeniorityAwardsDecorator.getGroup (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator — DECLARES_METHOD → notification.listeners.SeniorityAwardsDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator — DECLARES_METHOD → notification.listeners.SeniorityAwardsDecorator.getType (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator — DECLARES_METHOD → notification.listeners.SeniorityAwardsDecorator.isPinned (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator — DECLARES_METHOD → notification.listeners.SeniorityAwardsDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.SeniorityAwardsDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.SeniorityAwardsLogSpaces — INHERITS → __builtin__.str (Runtime class __bases__)
- notification.listeners.SeniorityAwardsLogSpaces — INHERITS → enum.Enum (Runtime class __bases__)
- notification.listeners.SeniorityAwardsManualClaimListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsManualClaimListener._SeniorityAwardsManualClaimListener__NotifyHandler (Runtime class dictionary)
- notification.listeners.SeniorityAwardsManualClaimListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsManualClaimListener._SeniorityAwardsManualClaimListener__tryNotify (Runtime class dictionary)
- notification.listeners.SeniorityAwardsManualClaimListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsManualClaimListener.start (Runtime class dictionary)
- notification.listeners.SeniorityAwardsManualClaimListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsManualClaimListener.stop (Runtime class dictionary)
- notification.listeners.SeniorityAwardsManualClaimListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.SeniorityAwardsStateListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsStateListener._SeniorityAwardsStateListener__checkLastEventState (Runtime class dictionary)
- notification.listeners.SeniorityAwardsStateListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsStateListener._SeniorityAwardsStateListener__pushPause (Runtime class dictionary)
- notification.listeners.SeniorityAwardsStateListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsStateListener._SeniorityAwardsStateListener__pushPauseFinished (Runtime class dictionary)
- notification.listeners.SeniorityAwardsStateListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsStateListener.start (Runtime class dictionary)
- notification.listeners.SeniorityAwardsStateListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsStateListener.stop (Runtime class dictionary)
- notification.listeners.SeniorityAwardsStateListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.SeniorityAwardsStorageKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.listeners.SeniorityAwardsTokenListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__isFirstEntry (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__onBalanceUpdate (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__onUpdated (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__tryNotify (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsTokenListener._SeniorityAwardsTokenListener__updateLastShownTimestamp (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsTokenListener._createDecorator (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsTokenListener._createNotificationData (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsTokenListener.start (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsTokenListener.stop (Runtime class dictionary)
- notification.listeners.SeniorityAwardsTokenListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.SeniorityAwardsVehicleSelectionListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__onUpdated (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__onVehicleSelectionChanged (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsVehicleSelectionListener._SeniorityAwardsVehicleSelectionListener__tryNotify (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsVehicleSelectionListener._createDecorator (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsVehicleSelectionListener._createNotificationData (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsVehicleSelectionListener.start (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener — DECLARES_METHOD → notification.listeners.SeniorityAwardsVehicleSelectionListener.stop (Runtime class dictionary)
- notification.listeners.SeniorityAwardsVehicleSelectionListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.ServiceChannelListener — DECLARES_METHOD → notification.listeners.ServiceChannelListener._ServiceChannelListener__getMessageDecorator (Runtime class dictionary)
- notification.listeners.ServiceChannelListener — DECLARES_METHOD → notification.listeners.ServiceChannelListener._ServiceChannelListener__isCollectionsSMType (Runtime class dictionary)
- notification.listeners.ServiceChannelListener — DECLARES_METHOD → notification.listeners.ServiceChannelListener._ServiceChannelListener__isCollectionsSysMessageTypes (Runtime class dictionary)
- notification.listeners.ServiceChannelListener — DECLARES_METHOD → notification.listeners.ServiceChannelListener._ServiceChannelListener__makeNotification (Runtime class dictionary)
- notification.listeners.ServiceChannelListener — DECLARES_METHOD → notification.listeners.ServiceChannelListener._ServiceChannelListener__needToLowerPriority (Runtime class dictionary)
- notification.listeners.ServiceChannelListener — DECLARES_METHOD → notification.listeners.ServiceChannelListener._ServiceChannelListener__onMessageReceived (Runtime class dictionary)
- notification.listeners.ServiceChannelListener — DECLARES_METHOD → notification.listeners.ServiceChannelListener.start (Runtime class dictionary)
- notification.listeners.ServiceChannelListener — DECLARES_METHOD → notification.listeners.ServiceChannelListener.stop (Runtime class dictionary)
- notification.listeners.ServiceChannelListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.SimpleNotifier — DECLARES_METHOD → notification.listeners.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- notification.listeners.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__getCurrentViewVehicleCD (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__onVehicleXPUpdated (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__processVehicle (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__processVehicles (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener._SkillTreePerkAvailableListener__tryNotify (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener._createDecorator (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener._createNotificationData (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener._notifyOrRemove (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener._removeNotification (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener.start (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — DECLARES_METHOD → notification.listeners.SkillTreePerkAvailableListener.stop (Runtime class dictionary)
- notification.listeners.SkillTreePerkAvailableListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- notification.listeners.SwitchState — INHERITS → enum.Enum (Runtime class __bases__)
- notification.listeners.SwitcherListener — DECLARES_METHOD → notification.listeners.SwitcherListener._SwitcherListener__addMessage (Runtime class dictionary)
- notification.listeners.SwitcherListener — DECLARES_METHOD → notification.listeners.SwitcherListener._SwitcherListener__fillCurrentStates (Runtime class dictionary)
- notification.listeners.SwitcherListener — DECLARES_METHOD → notification.listeners.SwitcherListener._SwitcherListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.SwitcherListener — DECLARES_METHOD → notification.listeners.SwitcherListener.start (Runtime class dictionary)
- notification.listeners.SwitcherListener — DECLARES_METHOD → notification.listeners.SwitcherListener.stop (Runtime class dictionary)
- notification.listeners.SwitcherListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.TankPremiumListener — DECLARES_METHOD → notification.listeners.TankPremiumListener._TankPremiumListener__addListeners (Runtime class dictionary)
- notification.listeners.TankPremiumListener — DECLARES_METHOD → notification.listeners.TankPremiumListener._TankPremiumListener__onTankPremiumActiveChanged (Runtime class dictionary)
- notification.listeners.TankPremiumListener — DECLARES_METHOD → notification.listeners.TankPremiumListener._TankPremiumListener__removeListeners (Runtime class dictionary)
- notification.listeners.TankPremiumListener — DECLARES_METHOD → notification.listeners.TankPremiumListener.start (Runtime class dictionary)
- notification.listeners.TankPremiumListener — DECLARES_METHOD → notification.listeners.TankPremiumListener.stop (Runtime class dictionary)
- notification.listeners.TankPremiumListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter — DECLARES_METHOD → notification.listeners.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- notification.listeners.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.UpgradeTrophyDeviceListener — DECLARES_METHOD → notification.listeners.UpgradeTrophyDeviceListener._UpgradeTrophyDeviceListener__onServerSettingsChange (Runtime class dictionary)
- notification.listeners.UpgradeTrophyDeviceListener — DECLARES_METHOD → notification.listeners.UpgradeTrophyDeviceListener.start (Runtime class dictionary)
- notification.listeners.UpgradeTrophyDeviceListener — DECLARES_METHOD → notification.listeners.UpgradeTrophyDeviceListener.stop (Runtime class dictionary)
- notification.listeners.UpgradeTrophyDeviceListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.clear (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.fini (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.getContact (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.getUserName (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.getUserRating (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.getUserTags (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — DECLARES_METHOD → notification.listeners.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- notification.listeners.UsersInfoHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- notification.listeners.VehSkillTreePerkAvailableDecorator — DECLARES_METHOD → notification.listeners.VehSkillTreePerkAvailableDecorator.getGroup (Runtime class dictionary)
- notification.listeners.VehSkillTreePerkAvailableDecorator — DECLARES_METHOD → notification.listeners.VehSkillTreePerkAvailableDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.VehSkillTreePerkAvailableDecorator — DECLARES_METHOD → notification.listeners.VehSkillTreePerkAvailableDecorator.getType (Runtime class dictionary)
- notification.listeners.VehSkillTreePerkAvailableDecorator — DECLARES_METHOD → notification.listeners.VehSkillTreePerkAvailableDecorator.isPinned (Runtime class dictionary)
- notification.listeners.VehSkillTreePerkAvailableDecorator — DECLARES_METHOD → notification.listeners.VehSkillTreePerkAvailableDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.VehSkillTreePerkAvailableDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.VehiclePostProgressionUnlockListener — DECLARES_METHOD → notification.listeners.VehiclePostProgressionUnlockListener._VehiclePostProgressionUnlockListener__onVehicleBecomeElite (Runtime class dictionary)
- notification.listeners.VehiclePostProgressionUnlockListener — DECLARES_METHOD → notification.listeners.VehiclePostProgressionUnlockListener.start (Runtime class dictionary)
- notification.listeners.VehiclePostProgressionUnlockListener — DECLARES_METHOD → notification.listeners.VehiclePostProgressionUnlockListener.stop (Runtime class dictionary)
- notification.listeners.VehiclePostProgressionUnlockListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.VehicleSelectionNotificationLogger — DECLARES_METHOD → notification.listeners.VehicleSelectionNotificationLogger.handleClickAction (Runtime class dictionary)
- notification.listeners.VehicleSelectionNotificationLogger — DECLARES_METHOD → notification.listeners.VehicleSelectionNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- notification.listeners.VehicleSelectionNotificationLogger — INHERITS → uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- notification.listeners.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- notification.listeners.WGNCPopUpDecorator — DECLARES_METHOD → notification.listeners.WGNCPopUpDecorator._make (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator — DECLARES_METHOD → notification.listeners.WGNCPopUpDecorator._makeButtonsLayout (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator — DECLARES_METHOD → notification.listeners.WGNCPopUpDecorator.getGroup (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator — DECLARES_METHOD → notification.listeners.WGNCPopUpDecorator.getOrder (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator — DECLARES_METHOD → notification.listeners.WGNCPopUpDecorator.getSavedData (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator — DECLARES_METHOD → notification.listeners.WGNCPopUpDecorator.getType (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator — DECLARES_METHOD → notification.listeners.WGNCPopUpDecorator.update (Runtime class dictionary)
- notification.listeners.WGNCPopUpDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.listeners.WGNC_DATA_PROXY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.WinbackSelectableRewardReminderDecorator — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeEntity (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminderDecorator — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeSettings (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminderDecorator — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminderDecorator.getGroup (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminderDecorator — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminderDecorator.getType (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminderDecorator — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminderDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.listeners.WinbackSelectableRewardReminder — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminder._WinbackSelectableRewardReminder__addListeners (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminder._WinbackSelectableRewardReminder__removeListeners (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminder._WinbackSelectableRewardReminder__tryNotify (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminder._createDecorator (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminder.start (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder — DECLARES_METHOD → notification.listeners.WinbackSelectableRewardReminder.stop (Runtime class dictionary)
- notification.listeners.WinbackSelectableRewardReminder — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- notification.listeners.XMPP_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.XpTranslationRatesDiscountsListener — DECLARES_PROPERTY → notification.listeners.XpTranslationRatesDiscountsListener._discountTypeName (Runtime property descriptor)
- notification.listeners.XpTranslationRatesDiscountsListener — INHERITS → notification.listeners.BaseExchangeRateWithDiscountsListener (Runtime class __bases__)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._ClanAppsListener__addUserNotification (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._ClanAppsListener__updateNotificationState (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._addMultiNotification (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._addSingleNotification (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._canBeShown (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._getMultiNotification (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._getNewReceivedItemType (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._getStoredReceivedItems (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._onProxyDataItemShow (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._removeAllNotifications (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener._updateAllNotifications (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener.onAccountClanProfileChanged (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener.onClanAppStateChanged (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener.onUserNamesReceived (Runtime class dictionary)
- notification.listeners._ClanAppsListener — DECLARES_METHOD → notification.listeners._ClanAppsListener.stop (Runtime class dictionary)
- notification.listeners._ClanAppsListener — INHERITS → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- notification.listeners._ClanAppsListener — INHERITS → notification.listeners._ClanNotificationsCommonListener (Runtime class __bases__)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._addMultiNotification (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._addSingleNotification (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._canBeShown (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._getMultiNotification (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._getNewReceivedItemType (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._getNotMarkedItemsByType (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._getStoredReceivedItems (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._onProxyDataItemShow (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._removeAllNotifications (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._removeNotifications (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener._updateAllNotifications (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener.onAccountClanProfileChanged (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener.onClanEnableChanged (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener.start (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — DECLARES_METHOD → notification.listeners._ClanNotificationsCommonListener.stop (Runtime class dictionary)
- notification.listeners._ClanNotificationsCommonListener — INHERITS → gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- notification.listeners._ClanNotificationsCommonListener — INHERITS → notification.listeners._WGNCNotificationListener (Runtime class __bases__)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener._ClanPersonalInvitesListener__updateNotificationsByTypes (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener._addMultiNotification (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener._addSingleNotification (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener._canBeShown (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener._getMultiNotification (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener._getNewReceivedItemType (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener._onProxyDataItemShow (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener._removeAllNotifications (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener._updateAllNotifications (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener.onAccountClanProfileChanged (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener.onAccountWebVitalInfoChanged (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — DECLARES_METHOD → notification.listeners._ClanPersonalInvitesListener.onClanInvitesStateChanged (Runtime class dictionary)
- notification.listeners._ClanPersonalInvitesListener — INHERITS → notification.listeners._ClanNotificationsCommonListener (Runtime class __bases__)
- notification.listeners._FeatureState — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners._NotificationListener — DECLARES_METHOD → notification.listeners._NotificationListener.request (Runtime class dictionary)
- notification.listeners._NotificationListener — DECLARES_METHOD → notification.listeners._NotificationListener.start (Runtime class dictionary)
- notification.listeners._NotificationListener — DECLARES_METHOD → notification.listeners._NotificationListener.stop (Runtime class dictionary)
- notification.listeners._NotificationListener — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getAdditionalBonusState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getCollectorVehicleState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getDailyQuestsState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getDogTagsUnlockingState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getFreeXpReserveState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getMapsTrainingState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getNDQState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getPiggyBankState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getPlayerSubscriptionsState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getPreferredMapsState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getPremQuestsState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getSquadPremiumState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getW2gtState (Runtime class dictionary)
- notification.listeners._StateExtractor — DECLARES_METHOD → notification.listeners._StateExtractor.getWeeklyQuestsState (Runtime class dictionary)
- notification.listeners._StateExtractor — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners._WGNCListenersContainer — DECLARES_METHOD → notification.listeners._WGNCListenersContainer.start (Runtime class dictionary)
- notification.listeners._WGNCListenersContainer — DECLARES_METHOD → notification.listeners._WGNCListenersContainer.stop (Runtime class dictionary)
- notification.listeners._WGNCListenersContainer — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners._WGNCListener — DECLARES_METHOD → notification.listeners._WGNCListener._WGNCListener__onItemShowByAction (Runtime class dictionary)
- notification.listeners._WGNCListener — DECLARES_METHOD → notification.listeners._WGNCListener._WGNCListener__onItemShowByDefault (Runtime class dictionary)
- notification.listeners._WGNCListener — DECLARES_METHOD → notification.listeners._WGNCListener._WGNCListener__onItemUpdatedByAction (Runtime class dictionary)
- notification.listeners._WGNCListener — DECLARES_METHOD → notification.listeners._WGNCListener.onProviderEnabled (Runtime class dictionary)
- notification.listeners._WGNCListener — DECLARES_METHOD → notification.listeners._WGNCListener.start (Runtime class dictionary)
- notification.listeners._WGNCListener — DECLARES_METHOD → notification.listeners._WGNCListener.stop (Runtime class dictionary)
- notification.listeners._WGNCListener — INHERITS → notification.listeners._WGNCNotificationListener (Runtime class __bases__)
- notification.listeners._WGNCNotificationListener — DECLARES_METHOD → notification.listeners._WGNCNotificationListener.onProviderEnabled (Runtime class dictionary)
- notification.listeners._WGNCNotificationListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.listeners.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- notification.listeners.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.listeners.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- notification.listeners.proto_getter — DECLARES_METHOD → notification.listeners.proto_getter.get (Runtime class dictionary)
- notification.listeners.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- notification.listeners.range — DECLARES_METHOD → notification.listeners.range._newrange__getitem_slice (Runtime class dictionary)
- notification.listeners.range — DECLARES_METHOD → notification.listeners.range.count (Runtime class dictionary)
- notification.listeners.range — DECLARES_METHOD → notification.listeners.range.index (Runtime class dictionary)
- notification.listeners.range — DECLARES_PROPERTY → notification.listeners.range.start (Runtime property descriptor)
- notification.listeners.range — DECLARES_PROPERTY → notification.listeners.range.step (Runtime property descriptor)
- notification.listeners.range — DECLARES_PROPERTY → notification.listeners.range.stop (Runtime property descriptor)
- notification.listeners.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- notification.listeners — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- notification.listeners — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- notification.listeners — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- notification.listeners — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- notification.listeners — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- notification.listeners — IMPORTS → gui.shared.events (Runtime module namespace reference)
- notification.listeners — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- notification.listeners — IMPORTS → gui.wgnc.settings (Runtime module namespace reference)
- notification.listeners — IMPORTS → helpers.dependency (Runtime module namespace reference)
- notification.listeners — IMPORTS → helpers.i18n (Runtime module namespace reference)
- notification.listeners — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- notification.listeners — IMPORTS → itertools (Runtime module namespace reference)
- notification.listeners — IMPORTS → json (Runtime module namespace reference)
- notification.listeners — IMPORTS → logging (Runtime module namespace reference)
- notification.listeners — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)
- notification.listeners — IMPORTS → time (Runtime module namespace reference)
- notification.listeners — IMPORTS → uuid (Runtime module namespace reference)
- notification.listeners — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:37Z | runtime_introspection | Read-only REPL inventory: 1357 symbols and 1317 relationships.
