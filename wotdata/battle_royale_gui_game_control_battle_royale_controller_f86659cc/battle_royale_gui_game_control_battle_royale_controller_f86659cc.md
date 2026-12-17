# battle_royale.gui.game_control.battle_royale_controller runtime API

- Module: battle_royale.gui.game_control.battle_royale_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:10Z
- Symbols: 565
- Resources: 0

## Runtime symbols

### battle_royale.gui.game_control.battle_royale_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "AmmoTypes", 
    "BATTLE_ROYALE_GAME_LIMIT_TYPE", 
    "BATTLE_ROYALE_GROUPS_ID", 
    "BATTLE_ROYALE_SCENE", 
    "BATTLE_ROYALE_STATS_ENABLED", 
    "BRVoiceOverController", 
    "BR_COIN", 
    "BattleReplay", 
    "BattleRoyaleConfig", 
    "BattleRoyaleController", 
    "BattleRoyaleModeState", 
    "BattleRoyalePerfProblems", 
    "BattleRoyaleProgressionPoints", 
    "BattleRoyaleSeason", 
    "BattleRoyaleSubMode", 
    "BigWorld", 
    "CURRENT_VEHICLE", 
    "Configs", 
    "DynamicMoney", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI_NATIONS_ORDER_INDEX", 
    "GUI_SETTINGS", 
    "HARDWARE_SCORE_PARAMS", 
    "IBRProgressionOnTokensController", 
    "IBattleRoyaleController", 
    "IBattleRoyaleTournamentController", 
    "IBattleSessionProvider", 
    "IEventsCache", 
    "IEventsNotificationsController", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IHangarSpaceSwitchController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPrbListener", 
    "LeavePrbAction", 
    "Notifiable", 
    "PERFORMANCE_GROUP_LIMITS", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PROFILE_DROPDOWN_KEYS", 
    "PeriodType", 
    "PeriodicNotifier", 
    "PrbAction", 
    "ProfilePageEvent", 
    "ProfileStatisticEvent", 
    "ProfileTechniqueEvent", 
    "QUEUE_TYPE", 
    "R", 
    "REQ_CRITERIA", 
    "ROYALE_INTRO_VIDEO_SHOWN_FOR_SEASON", 
    "ROYALE_VEHICLE", 
    "SELECTOR_BATTLE_TYPES", 
    "SERVER_CMD_CHANGE_HANGAR", 
    "SERVER_CMD_CHANGE_HANGAR_PREM", 
    "STP_COIN", 
    "SUB_MODE_ID_KEY", 
    "SeasonProvider", 
    "SelectorBattleTypesUtils", 
    "ShellParams", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "VEHICLE_TAGS", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "VIEW_ALIAS", 
    "_PERIOD_INFO_TO_MOD_STATE", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "events", 
    "first", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_prbLoader", 
    "getGraphicsEngineValue", 
    "getParentWindow", 
    "groupby", 
    "isBattleRoyale", 
    "json", 
    "logging", 
    "lzip", 
    "makeTupleByDict", 
    "namedtuple", 
    "nextTick", 
    "partial", 
    "season_common", 
    "showBrowserOverlayView", 
    "showInfoPage", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.ARENA_BONUS_TYPE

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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings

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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings", 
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

### battle_royale.gui.game_control.battle_royale_controller.AmmoTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BASIC_SHELL", 
    "CHARGE1", 
    "CHARGE2", 
    "CHARGE3", 
    "CHARGE4", 
    "CHARGES", 
    "ITEM", 
    "PREMIUM_SHELL", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.BATTLE_ROYALE_GAME_LIMIT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HARDWARE_PARAMS", 
    "SYSTEM_DATA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.BATTLE_ROYALE_GROUPS_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.battle_royale_controller.BATTLE_ROYALE_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.battle_royale_controller.BATTLE_ROYALE_STATS_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BRVoiceOverController__compactDescrToSwitchValue", 
    "_BRVoiceOverController__isRuRealm", 
    "_BRVoiceOverController__onVehicleEnterWorld", 
    "_BRVoiceOverController__switchRuValue", 
    "_BRVoiceOverController__updateBattleSwitches", 
    "activate", 
    "deactivate", 
    "fini", 
    "init", 
    "onAvatarBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__compactDescrToSwitchValue

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__isRuRealm

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__onVehicleEnterWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__switchRuValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__updateBattleSwitches

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BR_COIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleRoyaleConfig__packStpCoinAwardConfig", 
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.BattleRoyaleConfig"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig._BattleRoyaleConfig__packStpCoinAwardConfig

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 100, 
  "attribute_names": [
    "MAX_STORED_ARENAS_RESULTS", 
    "TOKEN_QUEST_ID", 
    "_BattleRoyaleController__analyzeClientSystem", 
    "_BattleRoyaleController__battleRoyaleTournamentController", 
    "_BattleRoyaleController__brProgression", 
    "_BattleRoyaleController__clear", 
    "_BattleRoyaleController__clearClientValues", 
    "_BattleRoyaleController__disableRoyaleMode", 
    "_BattleRoyaleController__doSelectBattleRoyalePrb", 
    "_BattleRoyaleController__doSelectBattleRoyaleTournamentPrb", 
    "_BattleRoyaleController__doSelectRandomPrb", 
    "_BattleRoyaleController__enableRoyaleMode", 
    "_BattleRoyaleController__eventAvailabilityUpdate", 
    "_BattleRoyaleController__eventsCache", 
    "_BattleRoyaleController__getBattleRoyaleSettings", 
    "_BattleRoyaleController__getCachedSettings", 
    "_BattleRoyaleController__getIntroVideoURL", 
    "_BattleRoyaleController__getProgressionPointsPerPlace", 
    "_BattleRoyaleController__getTournamentBannerAvailability", 
    "_BattleRoyaleController__getTournamentBannerTimerDelta", 
    "_BattleRoyaleController__hangarsSpace", 
    "_BattleRoyaleController__initBalanceCurrencies", 
    "_BattleRoyaleController__isBattleRoyaleMode", 
    "_BattleRoyaleController__isBattleRoyaleTournamentMode", 
    "_BattleRoyaleController__itemsCache", 
    "_BattleRoyaleController__lobbyContext", 
    "_BattleRoyaleController__notificationsCtrl", 
    "_BattleRoyaleController__onChangeProfileAlias", 
    "_BattleRoyaleController__onCheckSceneChange", 
    "_BattleRoyaleController__onEventNotification", 
    "_BattleRoyaleController__onProfileStatisticDispose", 
    "_BattleRoyaleController__onProfileStatisticSelectBattlesType", 
    "_BattleRoyaleController__onProfileTechniqueDispose", 
    "_BattleRoyaleController__onProfileTechniqueSelectBattlesType", 
    "_BattleRoyaleController__onSelectVehicleInHangar", 
    "_BattleRoyaleController__onServerSettingsChanged", 
    "_BattleRoyaleController__onVehicleChanged", 
    "_BattleRoyaleController__progressionPointsConfig", 
    "_BattleRoyaleController__resetTimer", 
    "_BattleRoyaleController__selectBattleRoyaleTournament", 
    "_BattleRoyaleController__selectRoyaleBattle", 
    "_BattleRoyaleController__serverSettingsChangeBrowserHandler", 
    "_BattleRoyaleController__sessionProvider", 
    "_BattleRoyaleController__spaceSwitchController", 
    "_BattleRoyaleController__timerNotifier", 
    "_BattleRoyaleController__timerTick", 
    "_BattleRoyaleController__timerUpdate", 
    "_BattleRoyaleController__tokenIsValid", 
    "_BattleRoyaleController__updateBalanceCurrencies", 
    "_BattleRoyaleController__updateDynamicCurrencies", 
    "_BattleRoyaleController__updateEquipmentCount", 
    "_BattleRoyaleController__updateRoyale", 
    "_BattleRoyaleController__updateRoyaleSettings", 
    "_BattleRoyaleController__updateTournamentBannerState", 
    "_createSeason", 
    "_doLeaveBattleRoyalePrb", 
    "fightClick", 
    "fini", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeSettings", 
    "getModeState", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "init", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "skeletons.gui.game_control.IBattleRoyaleController", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__analyzeClientSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__clearClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__disableRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__doSelectBattleRoyalePrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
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

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__doSelectBattleRoyaleTournamentPrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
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

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__doSelectRandomPrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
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

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__enableRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__eventAvailabilityUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getBattleRoyaleSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getCachedSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getIntroVideoURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getProgressionPointsPerPlace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getTournamentBannerAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 1001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getTournamentBannerTimerDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__initBalanceCurrencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__isBattleRoyaleMode

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__isBattleRoyaleTournamentMode

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onChangeProfileAlias

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onCheckSceneChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onEventNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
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
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileStatisticDispose

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileStatisticSelectBattlesType

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileTechniqueDispose

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileTechniqueSelectBattlesType

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onSelectVehicleInHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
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

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__progressionPointsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__selectBattleRoyaleTournament

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__selectRoyaleBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extData"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__serverSettingsChangeBrowserHandler

- Kind: method
- Signature: (self, browser, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "browser", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__timerNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__timerTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__tokenIsValid

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateBalanceCurrencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateDynamicCurrencies

- Kind: method
- Signature: (self, currencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencies"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateEquipmentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateRoyale

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateRoyaleSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateTournamentBannerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cycleInfo", 
      "seasonData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._doLeaveBattleRoyalePrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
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

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.fightClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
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

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController"
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController", 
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

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CeasefireAllServers", 
    "CeasefireCurrentServer", 
    "Finished", 
    "Regular", 
    "Unavailable", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyalePerfProblems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleRoyaleProgressionPoints(lastInRange, points)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lastInRange", 
    "points"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints", 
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

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleRoyaleProgressionPoints object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints", 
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

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleRoyaleProgressionPoints object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints", 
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

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints.lastInRange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints"
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints"
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildCycle"
  ], 
  "bases": [
    "season_common.GameSeason"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason._buildCycle

- Kind: method
- Signature: (self, idx, status, start, end, number, announceOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason", 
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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/royale_models.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.CURRENT_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.battle_royale_controller.Configs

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

### battle_royale.gui.game_control.battle_royale_controller.DynamicMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "UNDEFINED", 
    "isCompound", 
    "isDynCompound", 
    "isSpecCompound", 
    "toMoneyTuple"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.DynamicMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isDynCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.DynamicMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isSpecCompound

- Kind: method
- Signature: (self, currencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.DynamicMoney", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencies"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.DynamicMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.EVENT_BUS_SCOPE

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

### battle_royale.gui.game_control.battle_royale_controller.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### battle_royale.gui.game_control.battle_royale_controller.HARDWARE_SCORE_PARAMS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MAX_PARAMS", 
    "PARAM_CPU_CORES", 
    "PARAM_CPU_SCORE", 
    "PARAM_GPU_MEMORY", 
    "PARAM_GPU_SCORE", 
    "PARAM_GPU_SHARED", 
    "PARAM_RAM", 
    "PARAM_VIRTUAL_MEMORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController"
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController"
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onSelectBattleRoyaleTournament", 
    "onUpdatedParticipants", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isChangingToBattleRoyaleHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "participants"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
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
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache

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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

### battle_royale.gui.game_control.battle_royale_controller.IEventsNotificationsController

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

### battle_royale.gui.game_control.battle_royale_controller.IEventsNotificationsController.getEventsNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsNotificationsController", 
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

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader"
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader"
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader"
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader"
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader"
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader"
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader"
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader"
}

### battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IGuiLoader"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpace"
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache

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

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache"
}

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache"
}

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache", 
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

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache"
}

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext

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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext", 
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

### battle_royale.gui.game_control.battle_royale_controller.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IPrbListener"
}

### battle_royale.gui.game_control.battle_royale_controller.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IPrbListener"
}

### battle_royale.gui.game_control.battle_royale_controller.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.LeavePrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.Notifiable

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

### battle_royale.gui.game_control.battle_royale_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.Notifiable", 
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

### battle_royale.gui.game_control.battle_royale_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.Notifiable", 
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

### battle_royale.gui.game_control.battle_royale_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.Notifiable", 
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

### battle_royale.gui.game_control.battle_royale_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.Notifiable", 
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

### battle_royale.gui.game_control.battle_royale_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.Notifiable", 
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

### battle_royale.gui.game_control.battle_royale_controller.PREBATTLE_ACTION_NAME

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

### battle_royale.gui.game_control.battle_royale_controller.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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

### battle_royale.gui.game_control.battle_royale_controller.PROFILE_DROPDOWN_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "CLAN", 
    "COMP7", 
    "COMPANY", 
    "EPIC_RANDOM", 
    "EQUIPMENT", 
    "FALLOUT", 
    "FORTIFICATIONS", 
    "FORTIFICATIONS_BATTLES", 
    "FORTIFICATIONS_SORTIES", 
    "HISTORICAL", 
    "RANKED", 
    "RANKED_10X10", 
    "STATICTEAM", 
    "STATICTEAM_SEASON", 
    "TEAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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

### battle_royale.gui.game_control.battle_royale_controller.PeriodicNotifier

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

### battle_royale.gui.game_control.battle_royale_controller.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.PeriodicNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.PrbAction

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

### battle_royale.gui.game_control.battle_royale_controller.ProfilePageEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SELECT_PROFILE_ALIAS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.ProfileStatisticEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DISPOSE", 
    "SELECT_BATTLE_TYPE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.ProfileTechniqueEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DISPOSE", 
    "SELECT_BATTLE_TYPE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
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

### battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA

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

### battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA", 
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

### battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA", 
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

### battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA", 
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

### battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA", 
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

### battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA", 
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

### battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA", 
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

### battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA", 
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

### battle_royale.gui.game_control.battle_royale_controller.ROYALE_INTRO_VIDEO_SHOWN_FOR_SEASON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.battle_royale_controller.ROYALE_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.battle_royale_controller.SELECTOR_BATTLE_TYPES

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

### battle_royale.gui.game_control.battle_royale_controller.SERVER_CMD_CHANGE_HANGAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.battle_royale_controller.SERVER_CMD_CHANGE_HANGAR_PREM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.battle_royale_controller.STP_COIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.battle_royale_controller.SUB_MODE_ID_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider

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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider", 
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

### battle_royale.gui.game_control.battle_royale_controller.ShellParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_ShellParams__getShellDescriptor", 
    "_ShellParams__getShellType", 
    "_ShellParams__isModernHE", 
    "_extractRawParams", 
    "_getCompatible", 
    "avgDamage", 
    "avgDamagePerSecond", 
    "avgMutableDamage", 
    "avgPiercingPower", 
    "caliber", 
    "compatibles", 
    "criticalHitChance", 
    "damage", 
    "explosionRadius", 
    "getParamsDict", 
    "isBasic", 
    "maxShotDistance", 
    "normalizationAngle", 
    "penetrationLoss", 
    "piercingPower", 
    "piercingPowerTable", 
    "ricochetAngle", 
    "screensArmorMultiplier", 
    "shotSpeed", 
    "stunDurationList", 
    "stunMaxDuration", 
    "stunMinDuration"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.CompatibleParams"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__getShellDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__isModernHE

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams._extractRawParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgDamagePerSecond

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgMutableDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.caliber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.compatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.criticalHitChance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.damage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.explosionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.getParamsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.isBasic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.maxShotDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.normalizationAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.penetrationLoss

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.piercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.piercingPowerTable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.ricochetAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.screensArmorMultiplier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.shotSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunDurationList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunMaxDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunMinDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

### battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier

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

### battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier", 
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

### battle_royale.gui.game_control.battle_royale_controller.TimerNotifier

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

### battle_royale.gui.game_control.battle_royale_controller.TimerNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.TimerNotifier", 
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

### battle_royale.gui.game_control.battle_royale_controller.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.VIEW_ALIAS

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

### battle_royale.gui.game_control.battle_royale_controller._logger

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

### battle_royale.gui.game_control.battle_royale_controller.adisp_process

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

### battle_royale.gui.game_control.battle_royale_controller.first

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

### battle_royale.gui.game_control.battle_royale_controller.g_clientUpdateManager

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

### battle_royale.gui.game_control.battle_royale_controller.g_currentVehicle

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

### battle_royale.gui.game_control.battle_royale_controller.getGraphicsEngineValue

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
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.getParentWindow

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.groupby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

groupby(iterable[, keyfunc]) -> create an iterator which returns
(key, sub-iterator) grouped by each value of key(value).


Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_controller.isBattleRoyale

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]\n\nReturn a list of tuples, where each tuple contains the i-th element\nfrom each of the argument sequences.  The returned list is truncated\nin length to the length of the shortest argument sequence.", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.game_control.battle_royale_controller.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.game_control.battle_royale_controller.nextTick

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_controller.partial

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

### battle_royale.gui.game_control.battle_royale_controller.showBrowserOverlayView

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.game_control.battle_royale_controller.showInfoPage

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

### battle_royale.gui.game_control.battle_royale_controller.viewitems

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

- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings._getValue (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings._readSection (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings._readUserSection (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings._setValue (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearCache (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.convert (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getCounters (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFavorites (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilter (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getManualData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNotifications (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.rebindKey (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setCounters (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setFavorites (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setFilter (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setManualData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setNotifications (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.AmmoTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BATTLE_ROYALE_GAME_LIMIT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__compactDescrToSwitchValue (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__updateBattleSwitches (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.activate (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.deactivate (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__isRuRealm (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__switchRuValue (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig._BattleRoyaleConfig__packStpCoinAwardConfig (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig.asDict (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig.defaults (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig.replace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig — INHERITS → helpers.server_settings.BattleRoyaleConfig (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__analyzeClientSystem (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__clear (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__clearClientValues (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__disableRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__doSelectBattleRoyalePrb (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__doSelectBattleRoyaleTournamentPrb (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__doSelectRandomPrb (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__enableRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__eventAvailabilityUpdate (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getBattleRoyaleSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getCachedSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getIntroVideoURL (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getProgressionPointsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getTournamentBannerAvailability (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getTournamentBannerTimerDelta (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__initBalanceCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__isBattleRoyaleTournamentMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onChangeProfileAlias (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onCheckSceneChange (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onEventNotification (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileStatisticDispose (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileStatisticSelectBattlesType (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileTechniqueDispose (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileTechniqueSelectBattlesType (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onSelectVehicleInHangar (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onServerSettingsChanged (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onVehicleChanged (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__progressionPointsConfig (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__resetTimer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__serverSettingsChangeBrowserHandler (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__timerNotifier (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__timerTick (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__timerUpdate (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__tokenIsValid (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateBalanceCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateDynamicCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateEquipmentCount (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateRoyale (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateRoyaleSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateTournamentBannerState (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._createSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._doLeaveBattleRoyalePrb (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getModeSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getPlayerLevelInfo (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onLobbyInited (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController — INHERITS → skeletons.gui.game_control.IBattleRoyaleController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleModeState — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyalePerfProblems — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._asdict (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._make (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._replace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints.lastInRange (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints.points (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason._buildCycle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason — INHERITS → season_common.GameSeason (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSubMode — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.DynamicMoney — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isCompound (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.DynamicMoney — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isDynCompound (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.DynamicMoney — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isSpecCompound (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.DynamicMoney — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.toMoneyTuple (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.DynamicMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.HARDWARE_SCORE_PARAMS — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IEventsNotificationsController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsNotificationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.formatters (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.scale (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.tutorial (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.destroy (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.inited (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isPremium (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.space (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spaceID (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spacePath (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.clear (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IPrbListener — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IPrbListener.startPrbListening (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IPrbListener — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.IPrbListener.stopPrbListening (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IPrbListener — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IPrbListener.prbDispatcher (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IPrbListener — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.IPrbListener.prbEntity (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.LeavePrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.Notifiable.addNotificator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.Notifiable.addNotificators (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.Notifiable.clearNotification (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.Notifiable.startNotification (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.Notifiable.stopNotification (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.PROFILE_DROPDOWN_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.PeriodicNotifier — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.ProfilePageEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.ProfileStatisticEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.ProfileTechniqueEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.SELECTOR_BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._createSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getHostList (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getTimer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__getShellDescriptor (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__getShellType (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__isModernHE (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ShellParams._extractRawParams (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ShellParams._getCompatible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.ShellParams.getParamsDict (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgDamage (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgDamagePerSecond (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgMutableDamage (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgPiercingPower (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.caliber (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.compatibles (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.criticalHitChance (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.damage (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.explosionRadius (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.isBasic (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.maxShotDistance (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.normalizationAngle (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.penetrationLoss (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.piercingPower (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.piercingPowerTable (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.ricochetAngle (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.screensArmorMultiplier (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.shotSpeed (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunDurationList (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunMaxDuration (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunMinDuration (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams — INHERITS → gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.TimerNotifier — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_controller.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.TimerNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.groupby — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_controller — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_controller — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → BattleReplay (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → Event (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → items.vehicles (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → json (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → logging (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → season_common (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:10Z | runtime_introspection | Read-only REPL inventory: 565 symbols and 554 relationships.
