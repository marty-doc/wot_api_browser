# gui.game_control.epic_meta_game_ctrl runtime API

- Module: gui.game_control.epic_meta_game_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:26Z
- Symbols: 547
- Resources: 0

## Runtime symbols

### gui.game_control.epic_meta_game_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "BigWorld", 
    "CATEGORIES_ORDER", 
    "Configs", 
    "DialogsInterface", 
    "EPIC_CHOICE_REWARD_OFFER_GIFT_TOKENS", 
    "EPIC_LAST_CYCLE_ID", 
    "EPIC_META_GAME_LIMIT_TYPE", 
    "EPIC_PERF_GROUP", 
    "EPIC_SELECT_BONUS_NAME", 
    "EpicBattleMetaGameController", 
    "EpicMetaGameSkill", 
    "EpicMetaGameSkillLevel", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "GUI_ITEM_TYPE", 
    "GUI_START_BEHAVIOR", 
    "HARDWARE_SCORE_PARAMS", 
    "IBattleResultsService", 
    "IEpicBattleMetaGameController", 
    "IEventsCache", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "IQuestsController", 
    "ISettingsCore", 
    "InfoPageScrollToSection", 
    "LEVELUP_TOKEN_TEMPLATE", 
    "LUI_RULES", 
    "Notifiable", 
    "PERFORMANCE_GROUP_LIMITS", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PeriodicNotifier", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "REQ_CRITERIA", 
    "SELECTOR_BATTLE_TYPES", 
    "SeasonProvider", 
    "SelectorBattleTypesUtils", 
    "SimpleNotifier", 
    "SlotCategories", 
    "_VALID_PREBATTLE_TYPES", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "epic_helpers", 
    "event_dispatcher", 
    "first", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_prbLoader", 
    "getGraphicsEngineValue", 
    "getRankSettings", 
    "getVehicleClassFromVehicleType", 
    "i18n", 
    "insort_right", 
    "isDailyEpic", 
    "isWelcomeScreenViewed", 
    "itemgetter", 
    "iteritems", 
    "logging", 
    "nations", 
    "range", 
    "setWelcomeScreenViewed", 
    "showEpicBattlesPrimeTimeWindow", 
    "showFrontlineInfoWindow", 
    "showFrontlineWelcomeWindow", 
    "skipResponse", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.game_control.epic_meta_game_ctrl.ARENA_BONUS_TYPE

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

### gui.game_control.epic_meta_game_ctrl.AccountSettings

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

### gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings", 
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

### gui.game_control.epic_meta_game_ctrl.Configs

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

### gui.game_control.epic_meta_game_ctrl.EPIC_CHOICE_REWARD_OFFER_GIFT_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### gui.game_control.epic_meta_game_ctrl.EPIC_LAST_CYCLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.epic_meta_game_ctrl.EPIC_META_GAME_LIMIT_TYPE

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

### gui.game_control.epic_meta_game_ctrl.EPIC_PERF_GROUP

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

### gui.game_control.epic_meta_game_ctrl.EPIC_SELECT_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 122, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "MAX_STORED_ARENAS_RESULTS", 
    "_EpicBattleMetaGameController__addSkillPointsBonus", 
    "_EpicBattleMetaGameController__analyzeClientSystem", 
    "_EpicBattleMetaGameController__battleResultsService", 
    "_EpicBattleMetaGameController__clear", 
    "_EpicBattleMetaGameController__confirmFightButtonPressEnabled", 
    "_EpicBattleMetaGameController__eventsCache", 
    "_EpicBattleMetaGameController__getQuests", 
    "_EpicBattleMetaGameController__getReceivedGift", 
    "_EpicBattleMetaGameController__getVehCriteria", 
    "_EpicBattleMetaGameController__invalidateBattleAbilities", 
    "_EpicBattleMetaGameController__invalidateBattleAbilitiesForVehicle", 
    "_EpicBattleMetaGameController__invalidateBattleAbilityItems", 
    "_EpicBattleMetaGameController__isInValidPrebattle", 
    "_EpicBattleMetaGameController__itemsCache", 
    "_EpicBattleMetaGameController__limitedUIController", 
    "_EpicBattleMetaGameController__lobbyContext", 
    "_EpicBattleMetaGameController__metaSettings", 
    "_EpicBattleMetaGameController__offersProvider", 
    "_EpicBattleMetaGameController__onAvatarBecomePlayerAndSynced", 
    "_EpicBattleMetaGameController__onEventEnded", 
    "_EpicBattleMetaGameController__onInventoryUpdate", 
    "_EpicBattleMetaGameController__onSyncCompleted", 
    "_EpicBattleMetaGameController__onTokensUpdate", 
    "_EpicBattleMetaGameController__questController", 
    "_EpicBattleMetaGameController__serverSettingsChangeBrowserHandler", 
    "_EpicBattleMetaGameController__setData", 
    "_EpicBattleMetaGameController__settingsCore", 
    "_EpicBattleMetaGameController__showBattleResults", 
    "_EpicBattleMetaGameController__timerTick", 
    "_EpicBattleMetaGameController__timerUpdate", 
    "_EpicBattleMetaGameController__updateEpic", 
    "_EpicBattleMetaGameController__updateEpicMetaGameSettings", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "fini", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCombatReserves", 
    "getCompareVisibleVehiclesList", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getEventTimeLeft", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getModeSettings", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "init", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "showWelcomeScreenIfNeed", 
    "storeCycle"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "skeletons.gui.game_control.IEpicBattleMetaGameController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__addSkillPointsBonus

- Kind: method
- Signature: (self, bonuses, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonuses", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__analyzeClientSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__confirmFightButtonPressEnabled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getReceivedGift

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getVehCriteria

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "additionalCriteria", 
      "excludetBaseCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilities

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilitiesForVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilityItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__isInValidPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__metaSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onAvatarBecomePlayerAndSynced

- Kind: method
- Signature: (self, _, invalidItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "invalidItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onEventEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onSyncCompleted

- Kind: method
- Signature: (self, _, invalidItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "invalidItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__serverSettingsChangeBrowserHandler

- Kind: method
- Signature: (self, browser, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "browser", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__setData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__showBattleResults

- Kind: method
- Signature: (self, reusableInfo, _, resultsWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reusableInfo", 
      "_", 
      "resultsWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__timerTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__updateEpic

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__updateEpicMetaGameSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCombatReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getEventTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "additionalCriteria", 
      "excludetBaseCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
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

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.showWelcomeScreenIfNeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "epicMetaGameCtrl", 
    "getSkillInfo", 
    "isActivated", 
    "levels", 
    "maxLvl", 
    "price", 
    "skillID", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill"
}

### gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.getSkillInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.isActivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill"
}

### gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkillLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "eqID", 
    "icon", 
    "level", 
    "longDescr", 
    "longFilterAlert", 
    "name", 
    "shortDescr", 
    "shortFilterAlert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.epic_meta_game_ctrl.FUNCTIONAL_FLAG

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

### gui.game_control.epic_meta_game_ctrl.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.epic_meta_game_ctrl.GUI_START_BEHAVIOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.epic_meta_game_ctrl.HARDWARE_SCORE_PARAMS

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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService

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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IBattleResultsService", 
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

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IEventsCache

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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

### gui.game_control.epic_meta_game_ctrl.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

### gui.game_control.epic_meta_game_ctrl.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

### gui.game_control.epic_meta_game_ctrl.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

### gui.game_control.epic_meta_game_ctrl.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

### gui.game_control.epic_meta_game_ctrl.IGlobalListener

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

### gui.game_control.epic_meta_game_ctrl.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IGlobalListener", 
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

### gui.game_control.epic_meta_game_ctrl.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IGlobalListener", 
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

### gui.game_control.epic_meta_game_ctrl.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IGlobalListener", 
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

### gui.game_control.epic_meta_game_ctrl.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IGlobalListener", 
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

### gui.game_control.epic_meta_game_ctrl.IItemsCache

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

### gui.game_control.epic_meta_game_ctrl.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache"
}

### gui.game_control.epic_meta_game_ctrl.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache"
}

### gui.game_control.epic_meta_game_ctrl.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache", 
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

### gui.game_control.epic_meta_game_ctrl.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache"
}

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController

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

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController", 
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

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController", 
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

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController", 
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

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController"
}

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController"
}

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController"
}

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController", 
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

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController"
}

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController", 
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

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController", 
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

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController", 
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

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController", 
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

### gui.game_control.epic_meta_game_ctrl.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILimitedUIController"
}

### gui.game_control.epic_meta_game_ctrl.ILobbyContext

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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext", 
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

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider"
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getAllAvailableQuests", 
    "getCurrentModeQuestsForVehicle", 
    "getFirstAvailableQuest", 
    "getInventoryVehicles", 
    "getQuestForVehicle", 
    "getQuestGroups", 
    "isAnyQuestAvailable", 
    "isNewbiePlayer"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getAllAvailableQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getCurrentModeQuestsForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "notCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getFirstAvailableQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getInventoryVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getQuestForVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getQuestGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IQuestsController.isAnyQuestAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.IQuestsController.isNewbiePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore"
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore"
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore"
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore"
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore"
}

### gui.game_control.epic_meta_game_ctrl.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BATTLE_SCENARIOS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/info_page_scroll_to_section.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.LEVELUP_TOKEN_TEMPLATE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.game_control.epic_meta_game_ctrl.Notifiable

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

### gui.game_control.epic_meta_game_ctrl.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.Notifiable", 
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

### gui.game_control.epic_meta_game_ctrl.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.Notifiable", 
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

### gui.game_control.epic_meta_game_ctrl.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.Notifiable", 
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

### gui.game_control.epic_meta_game_ctrl.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.Notifiable", 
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

### gui.game_control.epic_meta_game_ctrl.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.Notifiable", 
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

### gui.game_control.epic_meta_game_ctrl.PREBATTLE_ACTION_NAME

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

### gui.game_control.epic_meta_game_ctrl.PREBATTLE_TYPE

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

### gui.game_control.epic_meta_game_ctrl.PeriodicNotifier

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

### gui.game_control.epic_meta_game_ctrl.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.PeriodicNotifier", 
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

### gui.game_control.epic_meta_game_ctrl.PrbAction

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

### gui.game_control.epic_meta_game_ctrl.QUEUE_TYPE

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

### gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA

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

### gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA", 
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

### gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA", 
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

### gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA", 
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

### gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA", 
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

### gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA", 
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

### gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA", 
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

### gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA", 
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

### gui.game_control.epic_meta_game_ctrl.SELECTOR_BATTLE_TYPES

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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider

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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SeasonProvider", 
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

### gui.game_control.epic_meta_game_ctrl.SimpleNotifier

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

### gui.game_control.epic_meta_game_ctrl.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SimpleNotifier", 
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

### gui.game_control.epic_meta_game_ctrl.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.epic_meta_game_ctrl._logger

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

### gui.game_control.epic_meta_game_ctrl.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.adisp_process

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

### gui.game_control.epic_meta_game_ctrl.first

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

### gui.game_control.epic_meta_game_ctrl.g_clientUpdateManager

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

### gui.game_control.epic_meta_game_ctrl.g_currentVehicle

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

### gui.game_control.epic_meta_game_ctrl.getGraphicsEngineValue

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

### gui.game_control.epic_meta_game_ctrl.getRankSettings

- Kind: function
- Signature: (settingsName=SETTINGS_NAMES.DEFAULT)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingsName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:player_ranks.SETTINGS_NAMES>"
    ], 
    "filename": "scripts/common/player_ranks.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.getVehicleClassFromVehicleType

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.insort_right

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

insort(a, x[, lo[, hi]])
insort_right(a, x[, lo[, hi]])

Insert item x in list a, and keep it sorted assuming a is sorted.

If x is already in a, insert it to the right of the rightmost x.

Optional args lo (default 0) and hi (default len(a)) bound the
slice of a to be searched.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "insort(a, x[, lo[, hi]])\ninsort_right(a, x[, lo[, hi]])\n\nInsert item x in list a, and keep it sorted assuming a is sorted.\n\nIf x is already in a, insert it to the right of the rightmost x.\n\nOptional args lo (default 0) and hi (default len(a)) bound the\nslice of a to be searched.\n", 
    "kind": "native_callable"
  }
}

### gui.game_control.epic_meta_game_ctrl.isDailyEpic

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
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.isWelcomeScreenViewed

- Kind: function
- Signature: (seasonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/frontline_account_settings.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.epic_meta_game_ctrl.iteritems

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

### gui.game_control.epic_meta_game_ctrl.range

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

### gui.game_control.epic_meta_game_ctrl.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.range", 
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

### gui.game_control.epic_meta_game_ctrl.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.range", 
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

### gui.game_control.epic_meta_game_ctrl.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.range", 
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

### gui.game_control.epic_meta_game_ctrl.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.range"
}

### gui.game_control.epic_meta_game_ctrl.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.range"
}

### gui.game_control.epic_meta_game_ctrl.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.range"
}

### gui.game_control.epic_meta_game_ctrl.setWelcomeScreenViewed

- Kind: function
- Signature: (seasonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/frontline_account_settings.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.showEpicBattlesPrimeTimeWindow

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
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.showFrontlineInfoWindow

- Kind: function
- Signature: (autoscrollSection=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "autoscrollSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.showFrontlineWelcomeWindow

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
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.skipResponse

- Kind: function
- Signature: (resultID, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resultID", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.epic_meta_game_ctrl.viewitems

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

### gui.game_control.epic_meta_game_ctrl.viewvalues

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EPIC_META_GAME_LIMIT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EPIC_PERF_GROUP — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__addSkillPointsBonus (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__analyzeClientSystem (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__clear (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__confirmFightButtonPressEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getReceivedGift (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getVehCriteria (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilities (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilitiesForVehicle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilityItems (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__isInValidPrebattle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onAvatarBecomePlayerAndSynced (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onEventEnded (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onInventoryUpdate (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onSyncCompleted (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onTokensUpdate (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__serverSettingsChangeBrowserHandler (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__setData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__showBattleResults (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__timerTick (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__timerUpdate (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__updateEpic (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__updateEpicMetaGameSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCombatReserves (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getEventTimeLeft (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getModeSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onDisconnected (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onLobbyInited (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.showWelcomeScreenIfNeed (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__metaSettings (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IEpicBattleMetaGameController (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkillLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.getSkillInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.category (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.isActivated (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.HARDWARE_SCORE_PARAMS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.clear (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.postResult (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.start (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IEventsCache.update (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IItemsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IItemsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IItemsCache.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IItemsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IItemsCache — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IItemsCache.update (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IItemsCache — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IItemsCache — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.IItemsCache.items (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IItemsCache — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isInited (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ILimitedUIController.version (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.start (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.stop (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.update (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IQuestsController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IQuestsController.getAllAvailableQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IQuestsController.getCurrentModeQuestsForVehicle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IQuestsController.getFirstAvailableQuest (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IQuestsController.getInventoryVehicles (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IQuestsController.getQuestForVehicle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IQuestsController.getQuestGroups (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IQuestsController.isAnyQuestAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.IQuestsController.isNewbiePlayer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection._initialize (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.Notifiable — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.Notifiable — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.Notifiable — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.Notifiable — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.Notifiable — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.PeriodicNotifier — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.SELECTOR_BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.SimpleNotifier — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.range — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.range — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.range.count (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.range — DECLARES_METHOD → gui.game_control.epic_meta_game_ctrl.range.index (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.range — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.range.start (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.range — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.range.step (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.range — DECLARES_PROPERTY → gui.game_control.epic_meta_game_ctrl.range.stop (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.epic_meta_game_ctrl — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.game_control.epic_meta_game_ctrl — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → adisp (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → nations (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:26Z | runtime_introspection | Read-only REPL inventory: 547 symbols and 543 relationships.
