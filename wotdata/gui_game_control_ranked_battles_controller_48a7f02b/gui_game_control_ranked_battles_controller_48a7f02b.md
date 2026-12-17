# gui.game_control.ranked_battles_controller runtime API

- Module: gui.game_control.ranked_battles_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:44Z
- Symbols: 989
- Resources: 0

## Runtime symbols

### gui.game_control.ranked_battles_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 108, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AWARDS_SIZES", 
    "AccountSettings", 
    "AwardBlock", 
    "BATTLE_MODE_VEHICLE_TAGS", 
    "BattleRankInfo", 
    "BigWorld", 
    "Currency", 
    "DEFAULT_RANK", 
    "Division", 
    "ENTITLEMENT_EVENT_TOKEN", 
    "EVENT_BUS_SCOPE", 
    "EVENT_TYPE", 
    "Event", 
    "EventInfoModel", 
    "FINAL_LEADER_QUEST", 
    "FINAL_QUEST_PATTERN", 
    "FUNCTIONAL_FLAG", 
    "IBattleResultsService", 
    "IConnectionManager", 
    "IEventsCache", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRankedBattlesController", 
    "IWebController", 
    "MAX_GROUPS_IN_DIVISION", 
    "NOT_IN_LEAGUES_QUEST", 
    "Notifiable", 
    "PREBATTLE_ACTION_NAME", 
    "PRE_QUEUE_RESTRICTION", 
    "PrbAction", 
    "PrimeTimeStatus", 
    "RANKEDBATTLES_ALIASES", 
    "RANKEDBATTLES_CONSTS", 
    "RANKED_LAST_CYCLE_ID", 
    "RANKED_WEB_INFO", 
    "RANKED_WEB_INFO_UPDATE", 
    "REQ_CRITERIA", 
    "Rank", 
    "RankChangeStates", 
    "RankData", 
    "RankProgress", 
    "RankState", 
    "RankStep", 
    "RankedAlertData", 
    "RankedBattlesController", 
    "RankedBattlesStatsComposer", 
    "RankedSeason", 
    "RankedSelectableRewardManager", 
    "RankedSoundManager", 
    "RankedWebSeasonProvider", 
    "RankedYearPositionProvider", 
    "SELECTOR_BATTLE_TYPES", 
    "SFViewLoadParams", 
    "STANDARD_POINTS_COUNT", 
    "SeasonProvider", 
    "ShieldStatus", 
    "ShowRankedPageCallback", 
    "SimpleNotifier", 
    "Sounds", 
    "SwitchState", 
    "TimerNotifier", 
    "UNDEFINED_LEAGUE_ID", 
    "UNDEFINED_WEB_INFO", 
    "ValidationResult", 
    "Vehicle", 
    "YEAR_AWARDS_ORDER", 
    "YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX", 
    "YEAR_POINTS_TOKEN", 
    "YEAR_STRIPE_CLIENT_TOKEN", 
    "YEAR_STRIPE_SERVER_TOKEN", 
    "ZERO_RANK_COUNT", 
    "ZERO_RANK_ID", 
    "_logger", 
    "_showRankedBattlePage", 
    "_showRankedBattlePageSeasonOff", 
    "_showSeparateWebView", 
    "absolute_import", 
    "adisp_process", 
    "createRankedBattlesWebHandlers", 
    "defaultdict", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "findFirst", 
    "first", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "g_prbLoader", 
    "getRankedAwardsFormatter", 
    "isRankedDaily", 
    "iteritems", 
    "itervalues", 
    "listvalues", 
    "logging", 
    "lrange", 
    "operator", 
    "range", 
    "ranked_helpers", 
    "season_common", 
    "setBattleTypeAsUnknown", 
    "sys", 
    "time_utils", 
    "toRomanRangeString", 
    "typing", 
    "viewitems"
  ]
}

### gui.game_control.ranked_battles_controller.ARENA_BONUS_TYPE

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

### gui.game_control.ranked_battles_controller.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.ranked_battles_controller.AccountSettings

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

### gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AccountSettings", 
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

### gui.game_control.ranked_battles_controller.AwardBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AwardBlock(rankID, awards, qID)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "awards", 
    "qID", 
    "rankID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.ranked_battles_controller.AwardBlock._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AwardBlock", 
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

### gui.game_control.ranked_battles_controller.AwardBlock._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AwardBlock object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AwardBlock", 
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

### gui.game_control.ranked_battles_controller.AwardBlock._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AwardBlock object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.AwardBlock", 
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

### gui.game_control.ranked_battles_controller.AwardBlock.awards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.AwardBlock"
}

### gui.game_control.ranked_battles_controller.AwardBlock.qID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.AwardBlock"
}

### gui.game_control.ranked_battles_controller.AwardBlock.rankID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.AwardBlock"
}

### gui.game_control.ranked_battles_controller.BattleRankInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleRankInfo(level, division, isGroup)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "division", 
    "isGroup", 
    "level"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.ranked_battles_controller.BattleRankInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.BattleRankInfo", 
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

### gui.game_control.ranked_battles_controller.BattleRankInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleRankInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.BattleRankInfo", 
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

### gui.game_control.ranked_battles_controller.BattleRankInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleRankInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.BattleRankInfo", 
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

### gui.game_control.ranked_battles_controller.BattleRankInfo.division

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.BattleRankInfo"
}

### gui.game_control.ranked_battles_controller.BattleRankInfo.isGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.BattleRankInfo"
}

### gui.game_control.ranked_battles_controller.BattleRankInfo.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.BattleRankInfo"
}

### gui.game_control.ranked_battles_controller.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.ranked_battles_controller.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.ranked_battles_controller.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.DEFAULT_RANK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "rank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "steps", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.ranked_battles.ranked_models.RankData"
}

### gui.game_control.ranked_battles_controller.Division

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_Division__currentRank", 
    "_Division__divisionID", 
    "_Division__isFinal", 
    "_Division__isPostQualification", 
    "_Division__isQualification", 
    "_Division__rankIDs", 
    "firstRank", 
    "getID", 
    "getRankUserId", 
    "getRankUserName", 
    "getRanksIDs", 
    "getUserID", 
    "getUserName", 
    "isCompleted", 
    "isCurrent", 
    "isFinal", 
    "isPostQualification", 
    "isQualification", 
    "isUnlocked", 
    "lastRank"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.Division.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.getRankUserId

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.getRankUserName

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.getRanksIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.getUserID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.isCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.isPostQualification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.isQualification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Division.isUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Division", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.ENTITLEMENT_EVENT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.game_control.ranked_battles_controller.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### gui.game_control.ranked_battles_controller.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.FINAL_LEADER_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.FINAL_QUEST_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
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

### gui.game_control.ranked_battles_controller.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonusType", 
      "iconType", 
      "sortDirection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IConnectionManager"
}

### gui.game_control.ranked_battles_controller.IEventsCache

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

### gui.game_control.ranked_battles_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

### gui.game_control.ranked_battles_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

### gui.game_control.ranked_battles_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

### gui.game_control.ranked_battles_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

### gui.game_control.ranked_battles_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache", 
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

### gui.game_control.ranked_battles_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

### gui.game_control.ranked_battles_controller.IGlobalListener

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

### gui.game_control.ranked_battles_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IGlobalListener", 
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

### gui.game_control.ranked_battles_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IGlobalListener", 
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

### gui.game_control.ranked_battles_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IGlobalListener", 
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

### gui.game_control.ranked_battles_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IGlobalListener", 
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

### gui.game_control.ranked_battles_controller.IItemsCache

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

### gui.game_control.ranked_battles_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IItemsCache"
}

### gui.game_control.ranked_battles_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IItemsCache", 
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

### gui.game_control.ranked_battles_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IItemsCache", 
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

### gui.game_control.ranked_battles_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IItemsCache"
}

### gui.game_control.ranked_battles_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IItemsCache", 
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

### gui.game_control.ranked_battles_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IItemsCache", 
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

### gui.game_control.ranked_battles_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IItemsCache"
}

### gui.game_control.ranked_battles_controller.ILobbyContext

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

### gui.game_control.ranked_battles_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext"
}

### gui.game_control.ranked_battles_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext"
}

### gui.game_control.ranked_battles_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ILobbyContext", 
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

### gui.game_control.ranked_battles_controller.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### gui.game_control.ranked_battles_controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController"
}

### gui.game_control.ranked_battles_controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.MAX_GROUPS_IN_DIVISION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.ranked_battles_controller.NOT_IN_LEAGUES_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### gui.game_control.ranked_battles_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### gui.game_control.ranked_battles_controller.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.game_control.ranked_battles_controller.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.game_control.ranked_battles_controller.RANKEDBATTLES_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 206, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.RANKEDBATTLES_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.RANKED_LAST_CYCLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.RANKED_WEB_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.RANKED_WEB_INFO_UPDATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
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

### gui.game_control.ranked_battles_controller.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_ICON_SIZES", 
    "getAchievedStepsCount", 
    "getDivision", 
    "getDivisionUserName", 
    "getID", 
    "getIcon", 
    "getProgress", 
    "getQuest", 
    "getQuests", 
    "getShieldStatus", 
    "getState", 
    "getStepsCountToAchieve", 
    "getType", 
    "getUserName", 
    "isAcquired", 
    "isCurrent", 
    "isFinal", 
    "isFirstInDivision", 
    "isInitial", 
    "isInitialForNextDivision", 
    "isLastInDivision", 
    "isLost", 
    "isNewForPlayer", 
    "isQualification", 
    "isRewardClaimed", 
    "isUnburnable", 
    "isVisualUnburnable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.Rank.getAchievedStepsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getDivisionUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getShieldStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getStepsCountToAchieve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isAcquired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isFirstInDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isInitialForNextDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isLastInDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isLost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isNewForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isQualification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isRewardClaimed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isUnburnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Rank.isVisualUnburnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankChangeStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BONUS_STEPS_EARNED", 
    "BONUS_STEP_EARNED", 
    "DIVISION_EARNED", 
    "LEAGUE_EARNED", 
    "NOTHING_CHANGED", 
    "QUAL_EARNED", 
    "QUAL_UNBURN_EARNED", 
    "RANK_EARNED", 
    "RANK_LOST", 
    "RANK_SHIELD_PROTECTED", 
    "RANK_UNBURN_PROTECTED", 
    "STEPS_EARNED", 
    "STEP_EARNED", 
    "STEP_LOST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.ranked_battles_controller.RankData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RankData(rank, steps)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "rank", 
    "steps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.ranked_battles_controller.RankData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankData", 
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

### gui.game_control.ranked_battles_controller.RankData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RankData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankData", 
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

### gui.game_control.ranked_battles_controller.RankData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RankData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankData", 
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

### gui.game_control.ranked_battles_controller.RankData.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankData"
}

### gui.game_control.ranked_battles_controller.RankData.steps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankData"
}

### gui.game_control.ranked_battles_controller.RankProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAcquiredSteps", 
    "getBonusSteps", 
    "getSteps"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.RankProgress.getAcquiredSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankProgress.getBonusSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankProgress.getSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACQUIRED", 
    "BONUS", 
    "CURRENT", 
    "LOST", 
    "NEW_FOR_PLAYER", 
    "NOT_ACQUIRED", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.ranked_battles_controller.RankStep

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getID", 
    "getState", 
    "isAcquired", 
    "isBonus", 
    "isCurrent", 
    "isLost", 
    "isNewForPlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.RankStep.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankStep.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankStep.isAcquired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankStep.isBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankStep.isCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankStep.isLost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankStep.isNewForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedAlertData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_RES_REASON_ROOT", 
    "_RES_ROOT", 
    "_getTooltip"
  ], 
  "bases": [
    "gui.periodic_battles.models.AlertData"
  ]
}

### gui.game_control.ranked_battles_controller.RankedAlertData._getTooltip

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedAlertData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 135, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_RankedBattlesController__battleResultsService", 
    "_RankedBattlesController__buildDivisions", 
    "_RankedBattlesController__buildGroupsForBattle", 
    "_RankedBattlesController__buildProgress", 
    "_RankedBattlesController__buildRank", 
    "_RankedBattlesController__canShowRankedPage", 
    "_RankedBattlesController__canShowSelectedPageID", 
    "_RankedBattlesController__clansController", 
    "_RankedBattlesController__clear", 
    "_RankedBattlesController__clearCaches", 
    "_RankedBattlesController__clearClientValues", 
    "_RankedBattlesController__connectionMgr", 
    "_RankedBattlesController__eventsCache", 
    "_RankedBattlesController__filterEnabledVehiclesCriteria", 
    "_RankedBattlesController__getBonusSteps", 
    "_RankedBattlesController__getCurrentCycleID", 
    "_RankedBattlesController__getCurrentOrPreviousSeason", 
    "_RankedBattlesController__getDynamicShieldStatus", 
    "_RankedBattlesController__getGroupsForBattle", 
    "_RankedBattlesController__getRank", 
    "_RankedBattlesController__getRankedDossier", 
    "_RankedBattlesController__getRankedSettings", 
    "_RankedBattlesController__getTokensAmount", 
    "_RankedBattlesController__hasMatchMakerGroups", 
    "_RankedBattlesController__hasPrimeTimesLeft", 
    "_RankedBattlesController__itemsCache", 
    "_RankedBattlesController__lobbyContext", 
    "_RankedBattlesController__onServerSettingsChanged", 
    "_RankedBattlesController__onShowBattleResults", 
    "_RankedBattlesController__onTokensUpdate", 
    "_RankedBattlesController__onUpdateLeagueSync", 
    "_RankedBattlesController__onUpdateRanked", 
    "_RankedBattlesController__onUpdateRankedSettings", 
    "_RankedBattlesController__openWebPageByCtx", 
    "_RankedBattlesController__partialFlushRanksCache", 
    "_RankedBattlesController__resetTimer", 
    "_RankedBattlesController__resizeRanksCache", 
    "_RankedBattlesController__saveWebOpenPageCtx", 
    "_RankedBattlesController__showBetweenSeason", 
    "_RankedBattlesController__showPreSeason", 
    "_RankedBattlesController__showYearlyLeaders", 
    "_RankedBattlesController__storeCycle", 
    "_RankedBattlesController__switchForcedToRankedPrb", 
    "_RankedBattlesController__timerTick", 
    "_RankedBattlesController__timerUpdate", 
    "_RankedBattlesController__updateSounds", 
    "_createSeason", 
    "_getAlertBlockData", 
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "fini", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getCurrentSeason", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getModeSettings", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "init", 
    "isAccountMastered", 
    "isAvailable", 
    "isBattlesPossible", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IRankedBattlesController", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildGroupsForBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildProgress

- Kind: method
- Signature: (self, rankID, stepsCount, bonusStepsCount, currentProgress, maxProgress, lastProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "rankID", 
      "stepsCount", 
      "bonusStepsCount", 
      "currentProgress", 
      "maxProgress", 
      "lastProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildRank

- Kind: method
- Signature: (self, rankID, stepsCount, bonusStepsCount, currentProgress, maxProgress, lastProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "rankID", 
      "stepsCount", 
      "bonusStepsCount", 
      "currentProgress", 
      "maxProgress", 
      "lastProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__canShowRankedPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__canShowSelectedPageID

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__clearCaches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__clearClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__filterEnabledVehiclesCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getBonusSteps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "lastProgress", 
      "currentProgress", 
      "maxAccRank", 
      "stepsToProgress", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getCurrentOrPreviousSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getDynamicShieldStatus

- Kind: method
- Signature: (self, rankID, isCurrentRank, currentShield, prevShield)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "rankID", 
      "isCurrentRank", 
      "currentShield", 
      "prevShield"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getGroupsForBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getRank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "lastShield", 
      "shield", 
      "rankID", 
      "bonusSteps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getRankedDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getRankedSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getTokensAmount

- Kind: method
- Signature: (self, tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__hasMatchMakerGroups

- Kind: method
- Signature: (self, division, divisionLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "division", 
      "divisionLayout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__hasPrimeTimesLeft

- Kind: method
- Signature: (self, currTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onShowBattleResults

- Kind: method
- Signature: (self, reusableInfo, composer, resultsWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reusableInfo", 
      "composer", 
      "resultsWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onUpdateLeagueSync

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onUpdateRanked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onUpdateRankedSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__openWebPageByCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__partialFlushRanksCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__resizeRanksCache

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__saveWebOpenPageCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__showBetweenSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__showPreSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__showYearlyLeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__switchForcedToRankedPrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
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

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__timerTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__updateSounds

- Kind: method
- Signature: (self, isRankedSoundMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRankedSoundMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cycleInfo", 
      "seasonData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_RankedBattlesStatsComposer__currentSeason", 
    "_RankedBattlesStatsComposer__getSeasonDossier", 
    "_RankedBattlesStatsComposer__settings", 
    "amountBattles", 
    "amountBattlesInLeagues", 
    "amountSteps", 
    "amountStepsInLeagues", 
    "bonusBattlesCount", 
    "cachedSeasonEfficiency", 
    "clear", 
    "currentSeasonEfficiency", 
    "currentSeasonEfficiencyDiff", 
    "dailyBonusBattles", 
    "dailyBonusBattlesIncome", 
    "divisionsStats", 
    "getDivisionEfficiencyPercent", 
    "hasSettings", 
    "itemsCache", 
    "persistentBonusBattles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer._RankedBattlesStatsComposer__getSeasonDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/stats_composer.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountBattlesInLeagues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountSteps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountStepsInLeagues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.bonusBattlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.cachedSeasonEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/stats_composer.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.currentSeasonEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.currentSeasonEfficiencyDiff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.dailyBonusBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.dailyBonusBattlesIncome

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.divisionsStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.getDivisionEfficiencyPercent

- Kind: method
- Signature: (self, divisionsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "divisionsID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/stats_composer.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.hasSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.persistentBonusBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer"
}

### gui.game_control.ranked_battles_controller.RankedSeason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildCycle", 
    "getUserName"
  ], 
  "bases": [
    "season_common.GameSeason"
  ]
}

### gui.game_control.ranked_battles_controller.RankedSeason._buildCycle

- Kind: method
- Signature: (self, idx, status, start, end, number, announceOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSeason", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "idx", 
      "status", 
      "start", 
      "end", 
      "number", 
      "announceOnly"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedSeason.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedSelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEATURE", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### gui.game_control.ranked_battles_controller.RankedSelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedSoundManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RankedSoundManager__isFirstEntrance", 
    "clear", 
    "onSoundModeChanged", 
    "setAmbient", 
    "setCustomProgressSound", 
    "setDefaultProgressSound", 
    "setOverlayStateOff", 
    "setOverlayStateOn", 
    "setProgressSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.RankedSoundManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSoundManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedSoundManager.onSoundModeChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSoundManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isRankedSoundMode", 
      "initialProgressionState"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedSoundManager.setAmbient

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSoundManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ambientType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedSoundManager.setCustomProgressSound

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSoundManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedSoundManager.setDefaultProgressSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSoundManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedSoundManager.setOverlayStateOff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSoundManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedSoundManager.setOverlayStateOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSoundManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedSoundManager.setProgressSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSoundManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "divisionUserID", 
      "isLoud"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedWebSeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_RankedWebSeasonProvider__callbackID", 
    "_RankedWebSeasonProvider__fakeInfo", 
    "_RankedWebSeasonProvider__getInvokeDelay", 
    "_RankedWebSeasonProvider__invoke", 
    "_RankedWebSeasonProvider__isStarted", 
    "_RankedWebSeasonProvider__lastUpdateTime", 
    "_RankedWebSeasonProvider__webController", 
    "_RankedWebSeasonProvider__webSeasonInfo", 
    "_setFakeSeasonInfo", 
    "clear", 
    "isStarted", 
    "lastUpdateTime", 
    "onInfoUpdated", 
    "seasonInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.RankedWebSeasonProvider._RankedWebSeasonProvider__getInvokeDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedWebSeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedWebSeasonProvider._RankedWebSeasonProvider__invoke

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedWebSeasonProvider", 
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

### gui.game_control.ranked_battles_controller.RankedWebSeasonProvider._setFakeSeasonInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedWebSeasonProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "league", 
      "position", 
      "isSprinter", 
      "isTop"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedWebSeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedWebSeasonProvider"
}

### gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.lastUpdateTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedWebSeasonProvider"
}

### gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.seasonInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedWebSeasonProvider"
}

### gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedWebSeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedWebSeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedYearPositionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_RankedYearPositionProvider__getInvokeDelay", 
    "_RankedYearPositionProvider__hasServerFinalToken", 
    "_RankedYearPositionProvider__invoke", 
    "_RankedYearPositionProvider__itemsCache", 
    "_RankedYearPositionProvider__webController", 
    "_setFakePosition", 
    "isStarted", 
    "start", 
    "stop", 
    "yearPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.RankedYearPositionProvider._RankedYearPositionProvider__getInvokeDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedYearPositionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/year_position_provider.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedYearPositionProvider._RankedYearPositionProvider__hasServerFinalToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedYearPositionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/year_position_provider.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedYearPositionProvider._RankedYearPositionProvider__invoke

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedYearPositionProvider", 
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

### gui.game_control.ranked_battles_controller.RankedYearPositionProvider._setFakePosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedYearPositionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/year_position_provider.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedYearPositionProvider.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedYearPositionProvider"
}

### gui.game_control.ranked_battles_controller.RankedYearPositionProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedYearPositionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/year_position_provider.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedYearPositionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedYearPositionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/year_position_provider.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.RankedYearPositionProvider.yearPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.RankedYearPositionProvider"
}

### gui.game_control.ranked_battles_controller.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### gui.game_control.ranked_battles_controller.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.game_control.ranked_battles_controller.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.SFViewLoadParams"
}

### gui.game_control.ranked_battles_controller.STANDARD_POINTS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.ranked_battles_controller.SeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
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

### gui.game_control.ranked_battles_controller.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cycleInfo", 
      "seasonData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "states", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID", 
      "primeTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedTime", 
      "groupIdentical"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.ShieldStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ShieldStatus(prevHP, hp, maxHP, shieldState, newShieldState)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hp", 
    "maxHP", 
    "newShieldState", 
    "prevHP", 
    "shieldState"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.ranked_battles_controller.ShieldStatus._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ShieldStatus", 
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

### gui.game_control.ranked_battles_controller.ShieldStatus._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ShieldStatus object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ShieldStatus", 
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

### gui.game_control.ranked_battles_controller.ShieldStatus._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ShieldStatus object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ShieldStatus", 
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

### gui.game_control.ranked_battles_controller.ShieldStatus.hp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.ShieldStatus"
}

### gui.game_control.ranked_battles_controller.ShieldStatus.maxHP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.ShieldStatus"
}

### gui.game_control.ranked_battles_controller.ShieldStatus.newShieldState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.ShieldStatus"
}

### gui.game_control.ranked_battles_controller.ShieldStatus.prevHP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.ShieldStatus"
}

### gui.game_control.ranked_battles_controller.ShieldStatus.shieldState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.ShieldStatus"
}

### gui.game_control.ranked_battles_controller.ShowRankedPageCallback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.SimpleNotifier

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

### gui.game_control.ranked_battles_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.SimpleNotifier", 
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

### gui.game_control.ranked_battles_controller.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "DESELECT_EVENT", 
    "FIRST_SELECT_EVENT", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_STATE", 
    "MAIN_PAGE_AMBIENT_OFF_EVENT", 
    "MAIN_PAGE_AMBIENT_ON_EVENT", 
    "MAIN_PAGE_AMBIENT_STATE", 
    "MAIN_PAGE_AMBIENT_STATE_1", 
    "MAIN_PAGE_AMBIENT_STATE_2", 
    "MAIN_PAGE_SPACE_NAME", 
    "MAIN_PAGE_STATE", 
    "MAIN_PAGE_STATE_OFF", 
    "MAIN_PAGE_STATE_ON", 
    "OVERLAY_HANGAR_FILTERED", 
    "OVERLAY_HANGAR_FILTERED_OFF", 
    "OVERLAY_HANGAR_FILTERED_ON", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SPACE_NAME", 
    "PROGRESSION_STATE", 
    "PROGRESSION_STATE_1_DIVISION", 
    "PROGRESSION_STATE_2_DIVISION", 
    "PROGRESSION_STATE_3_DIVISION", 
    "PROGRESSION_STATE_DEFAULT", 
    "PROGRESSION_STATE_LEAGUES", 
    "PROGRESSION_STATE_QUALIFICATION", 
    "PROGRESSION_STATE_SHOP", 
    "SELECT_EVENT", 
    "SUBVIEW_HANGAR_FILTERED", 
    "SUBVIEW_HANGAR_FILTERED_OFF", 
    "SUBVIEW_HANGAR_FILTERED_ON", 
    "SUBVIEW_HANGAR_GENERAL", 
    "SUBVIEW_HANGAR_GENERAL_OFF", 
    "SUBVIEW_HANGAR_GENERAL_ON", 
    "SUBVIEW_SPACE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.ranked_battles_controller.SwitchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DISABLED", 
    "ENABLED", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ranked_battles_controller.TimerNotifier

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

### gui.game_control.ranked_battles_controller.TimerNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.TimerNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.UNDEFINED_LEAGUE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.ranked_battles_controller.UNDEFINED_WEB_INFO

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "league", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "position", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "isSprinter", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "isTop", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

### gui.game_control.ranked_battles_controller.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.ranked_battles_controller.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ValidationResult", 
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

### gui.game_control.ranked_battles_controller.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ValidationResult", 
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

### gui.game_control.ranked_battles_controller.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.ValidationResult", 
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

### gui.game_control.ranked_battles_controller.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.ValidationResult"
}

### gui.game_control.ranked_battles_controller.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.ValidationResult"
}

### gui.game_control.ranked_battles_controller.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.ValidationResult"
}

### gui.game_control.ranked_battles_controller.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.YEAR_POINTS_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.YEAR_STRIPE_CLIENT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.YEAR_STRIPE_SERVER_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.game_control.ranked_battles_controller.ZERO_RANK_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.ranked_battles_controller.ZERO_RANK_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.ranked_battles_controller._logger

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

### gui.game_control.ranked_battles_controller._showRankedBattlePage

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller._showRankedBattlePageSeasonOff

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller._showSeparateWebView

- Kind: function
- Signature: (url, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "url", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ranked_battles_controller.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.adisp_process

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

### gui.game_control.ranked_battles_controller.createRankedBattlesWebHandlers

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
    "filename": "scripts/client/web/web_client_api/ranked_battles/__init__.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.defaultdict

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

### gui.game_control.ranked_battles_controller.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.first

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

### gui.game_control.ranked_battles_controller.g_clientUpdateManager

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

### gui.game_control.ranked_battles_controller.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.game_control.ranked_battles_controller.getRankedAwardsFormatter

- Kind: function
- Signature: (maxRewardsCount=7)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "maxRewardsCount"
    ], 
    "code_flags": 67, 
    "defaults": [
      "7"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.isRankedDaily

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.ranked_battles_controller.itervalues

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
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.ranked_battles_controller.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### gui.game_control.ranked_battles_controller.range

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

### gui.game_control.ranked_battles_controller.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.range", 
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

### gui.game_control.ranked_battles_controller.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.range", 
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

### gui.game_control.ranked_battles_controller.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ranked_battles_controller.range", 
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

### gui.game_control.ranked_battles_controller.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.range"
}

### gui.game_control.ranked_battles_controller.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.range"
}

### gui.game_control.ranked_battles_controller.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.range"
}

### gui.game_control.ranked_battles_controller.setBattleTypeAsUnknown

- Kind: function
- Signature: (bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/SelectorBattleTypesUtils.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.toRomanRangeString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "sequence", 
      "step", 
      "itemDelimiter", 
      "rangeDelimiter"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      ", ", 
      "-"
    ], 
    "filename": "scripts/client/gui/shared/formatters/ranges.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ranked_battles_controller.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.ranked_battles_controller.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.AwardBlock — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AwardBlock._asdict (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AwardBlock — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AwardBlock._make (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AwardBlock — DECLARES_METHOD → gui.game_control.ranked_battles_controller.AwardBlock._replace (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AwardBlock — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.AwardBlock.awards (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.AwardBlock — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.AwardBlock.qID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.AwardBlock — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.AwardBlock.rankID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.AwardBlock — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.BattleRankInfo — DECLARES_METHOD → gui.game_control.ranked_battles_controller.BattleRankInfo._asdict (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.BattleRankInfo — DECLARES_METHOD → gui.game_control.ranked_battles_controller.BattleRankInfo._make (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.BattleRankInfo — DECLARES_METHOD → gui.game_control.ranked_battles_controller.BattleRankInfo._replace (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.BattleRankInfo — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.BattleRankInfo.division (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.BattleRankInfo — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.BattleRankInfo.isGroup (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.BattleRankInfo — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.BattleRankInfo.level (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.BattleRankInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Currency — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Currency.convertExternal (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Currency — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Currency.currencyExternalName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Currency — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Currency.currencyInternalName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.getID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.getRankUserId (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.getRankUserName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.getRanksIDs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.getUserID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.getUserName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.isCompleted (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.isCurrent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.isFinal (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.isPostQualification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.isQualification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Division.isUnlocked (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.EventInfoModel — DECLARES_METHOD → gui.game_control.ranked_battles_controller.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel — DECLARES_METHOD → gui.game_control.ranked_battles_controller.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel — DECLARES_METHOD → gui.game_control.ranked_battles_controller.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel — DECLARES_METHOD → gui.game_control.ranked_battles_controller.EventInfoModel._getStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel — DECLARES_METHOD → gui.game_control.ranked_battles_controller.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel — DECLARES_METHOD → gui.game_control.ranked_battles_controller.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel — DECLARES_METHOD → gui.game_control.ranked_battles_controller.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel — DECLARES_METHOD → gui.game_control.ranked_battles_controller.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.fini (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.init (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.postResult (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IConnectionManager.url (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IItemsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IItemsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IItemsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IItemsCache — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.addListener (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.changeState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.fini (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.init (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.login (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.start (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.stop (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Notifiable — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Notifiable — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Notifiable — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Notifiable — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Notifiable — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RANKEDBATTLES_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RANKEDBATTLES_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.ranked_battles_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.ranked_battles_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.ranked_battles_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.ranked_battles_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.ranked_battles_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.ranked_battles_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.ranked_battles_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankChangeStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankData — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankData._asdict (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankData — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankData._make (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankData — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankData._replace (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankData — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankData.rank (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankData — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankData.steps (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankProgress — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankProgress.getAcquiredSteps (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankProgress — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankProgress.getBonusSteps (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankProgress — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankProgress.getSteps (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankProgress — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankStep — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankStep.getID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankStep.getState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankStep.isAcquired (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankStep.isBonus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankStep.isCurrent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankStep.isLost (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankStep.isNewForPlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedAlertData — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedAlertData._getTooltip (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedAlertData — INHERITS → gui.periodic_battles.models.AlertData (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildDivisions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildGroupsForBattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildProgress (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__canShowRankedPage (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__canShowSelectedPageID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__clearCaches (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__clearClientValues (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__filterEnabledVehiclesCriteria (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getBonusSteps (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getCurrentCycleID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getCurrentOrPreviousSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getDynamicShieldStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getGroupsForBattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getRankedDossier (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getRankedSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getTokensAmount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__hasMatchMakerGroups (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__hasPrimeTimesLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onShowBattleResults (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onTokensUpdate (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onUpdateLeagueSync (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onUpdateRanked (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onUpdateRankedSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__openWebPageByCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__partialFlushRanksCache (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__resetTimer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__resizeRanksCache (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__saveWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__showBetweenSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__showPreSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__showYearlyLeaders (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__storeCycle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__switchForcedToRankedPrb (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__timerTick (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__timerUpdate (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__updateSounds (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._createSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController._getAlertBlockData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.fini (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getClientRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getClientShields (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getCompensation (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getDivisions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getModeSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.init (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isBattlesPossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isUnset (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isYearGap (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.onDisconnected (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.onLobbyInited (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.runQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedBattlesController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedBattlesController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedBattlesController — INHERITS → skeletons.gui.game_control.IRankedBattlesController (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer._RankedBattlesStatsComposer__getSeasonDossier (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.getDivisionEfficiencyPercent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountBattlesInLeagues (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountSteps (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountStepsInLeagues (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.bonusBattlesCount (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.cachedSeasonEfficiency (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.currentSeasonEfficiency (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.currentSeasonEfficiencyDiff (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.dailyBonusBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.dailyBonusBattlesIncome (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.divisionsStats (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.hasSettings (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.persistentBonusBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedSeason — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSeason._buildCycle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSeason — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSeason.getUserName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSeason — INHERITS → season_common.GameSeason (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedSelectableRewardManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedSoundManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSoundManager.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSoundManager.onSoundModeChanged (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSoundManager.setAmbient (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSoundManager.setCustomProgressSound (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSoundManager.setDefaultProgressSound (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSoundManager.setOverlayStateOff (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSoundManager.setOverlayStateOn (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedSoundManager.setProgressSound (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedWebSeasonProvider._RankedWebSeasonProvider__getInvokeDelay (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedWebSeasonProvider._RankedWebSeasonProvider__invoke (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedWebSeasonProvider._setFakeSeasonInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.start (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.stop (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.isStarted (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.lastUpdateTime (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.seasonInfo (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedYearPositionProvider._RankedYearPositionProvider__getInvokeDelay (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedYearPositionProvider._RankedYearPositionProvider__hasServerFinalToken (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedYearPositionProvider._RankedYearPositionProvider__invoke (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedYearPositionProvider._setFakePosition (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedYearPositionProvider.start (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.RankedYearPositionProvider.stop (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedYearPositionProvider.isStarted (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.RankedYearPositionProvider.yearPosition (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getAchievedStepsCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getDivisionUserName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getIcon (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getProgress (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getQuest (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getShieldStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getStepsCountToAchieve (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getType (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.getUserName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isAcquired (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isCurrent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isFinal (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isFirstInDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isInitial (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isInitialForNextDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isLastInDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isLost (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isNewForPlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isQualification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isRewardClaimed (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isUnburnable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Rank.isVisualUnburnable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.SELECTOR_BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.SFViewLoadParams — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.ShieldStatus — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ShieldStatus._asdict (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ShieldStatus — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ShieldStatus._make (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ShieldStatus — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ShieldStatus._replace (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ShieldStatus — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.ShieldStatus.hp (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShieldStatus — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.ShieldStatus.maxHP (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShieldStatus — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.ShieldStatus.newShieldState (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShieldStatus — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.ShieldStatus.prevHP (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShieldStatus — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.ShieldStatus.shieldState (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShieldStatus — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.ShowRankedPageCallback — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.SimpleNotifier — DECLARES_METHOD → gui.game_control.ranked_battles_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Sounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.SwitchState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.TimerNotifier — DECLARES_METHOD → gui.game_control.ranked_battles_controller.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.TimerNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.ValidationResult — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ValidationResult._asdict (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ValidationResult — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ValidationResult._make (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ValidationResult — DECLARES_METHOD → gui.game_control.ranked_battles_controller.ValidationResult._replace (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ValidationResult — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.ValidationResult.ctx (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ValidationResult — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.ValidationResult.isValid (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ValidationResult — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.ValidationResult.restriction (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._buildCrew (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._compare (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._getDescriptor (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._getShortInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._mayPurchase (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle._sortByType (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.clearCustomState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.copyCrew (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getAnchors (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getCustomState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getMechanics (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getOutfit (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getRentPackage (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getShopIcon (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.hasLockMode (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.hasOutfit (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.hasStyle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.initCrew (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.installPostProgression (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isGroupReady (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.mayPurchase (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.mayRent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.mayRestore (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.setCustomState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_METHOD → gui.game_control.ranked_battles_controller.Vehicle.setOutfits (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.battleAbilities (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.battleBoosters (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.bonuses (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.buyPrices (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.canSell (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.canTradeIn (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.canTradeOff (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.chassis (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.clanLock (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.compactDescr (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.consumables (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.crew (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.crewIndices (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.discountPercentage (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.engine (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.fuelTank (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.fullDescription (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.groupIDs (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.gun (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.hasConsumables (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.hasCrew (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.hasShells (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.hasTurrets (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.health (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.icon (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.iconContour (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.iconSmall (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.iconUnique (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.invID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAlive (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isBroken (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isCollectible (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isCrewFull (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isDisabled (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isElite (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isEvent (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isExternalRent (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isFavorite (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isFullyElite (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isInBattle (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isInUnit (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isModeHidden (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isObserver (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isPremium (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isPurchased (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isRentable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isRented (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isScout (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isSecret (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isSelected (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isSpecial (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isTelecom (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isUnique (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isWotPlus (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.isXPToTman (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.lastCrew (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.level (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.lock (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.longUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.minRentDuration (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.minRentPrice (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.miscAttrs (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.modelState (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.modules (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.name (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.optDevices (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.outfits (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.postProgression (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.radio (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rentCompensation (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rentPackages (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.repairCost (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.restorePrice (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.role (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.roleActions (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.roleLabel (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.searchableUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.settings (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.setupLayouts (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.shells (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.shortUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.tags (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.turret (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.type (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.typeDescr (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.typeUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.unlockedBy (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.userName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.Vehicle.xp (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.range — DECLARES_METHOD → gui.game_control.ranked_battles_controller.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.range — DECLARES_METHOD → gui.game_control.ranked_battles_controller.range.count (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.range — DECLARES_METHOD → gui.game_control.ranked_battles_controller.range.index (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.range — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.range.start (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.range — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.range.step (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.range — DECLARES_PROPERTY → gui.game_control.ranked_battles_controller.range.stop (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.ranked_battles_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.ranked_battles_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.ranked_battles_controller — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.game_control.ranked_battles_controller — EXPOSES_RUNTIME_INSTANCE → gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo (Instance found in module global namespace)
- gui.game_control.ranked_battles_controller — EXPOSES_RUNTIME_INSTANCE → gui.ranked_battles.ranked_models.RankData (Instance found in module global namespace)
- gui.game_control.ranked_battles_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → gui.ranked_battles.ranked_helpers (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → operator (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → season_common (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → sys (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:44Z | runtime_introspection | Read-only REPL inventory: 989 symbols and 974 relationships.
