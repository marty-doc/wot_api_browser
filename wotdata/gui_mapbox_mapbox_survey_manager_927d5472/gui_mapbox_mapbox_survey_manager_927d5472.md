# gui.mapbox.mapbox_survey_manager runtime API

- Module: gui.mapbox.mapbox_survey_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:49Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### gui.mapbox.mapbox_survey_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "AlternativeQuestion", 
    "MAPBOX_SURVEYS", 
    "MapboxSurveyManager", 
    "QuestionType", 
    "SoftException", 
    "_logger", 
    "findFirst", 
    "findQuestionById", 
    "first", 
    "getSurvey", 
    "logging", 
    "operator", 
    "typing"
  ]
}

### gui.mapbox.mapbox_survey_manager.ARENA_BONUS_TYPE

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

### gui.mapbox.mapbox_survey_manager.AccountSettings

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

### gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AccountSettings", 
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

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AlternativeQuestion__isSynchronizedAnswers", 
    "_AlternativeQuestion__questionId", 
    "_alternatives", 
    "clear", 
    "getAlternative", 
    "getAlternatives", 
    "getConditions", 
    "getDependedQuestions", 
    "getLinkedQuestionId", 
    "getQuestionId", 
    "getQuestionType", 
    "isReadyToShow", 
    "isSyncronizedAnswers", 
    "selectAlternative"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.IQuestion"
  ]
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getAlternative

- Kind: method
- Signature: (self, questionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questionId"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getAlternatives

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getDependedQuestions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questionId"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getLinkedQuestionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getQuestionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getQuestionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.isReadyToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.isSyncronizedAnswers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.AlternativeQuestion.selectAlternative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MAPBOX_SURVEYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__clearSavedAnswers

- Kind: method
- Signature: (self, questionsGlobalIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questionsGlobalIndexes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__findQuestionToShow

- Kind: method
- Signature: (self, questions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__isShownAllQuestions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__processLinkedAnswers

- Kind: method
- Signature: (self, surveyData, question, newAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "surveyData", 
      "question", 
      "newAnswers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.canContinue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questionId"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.clearSurvey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getCurrentQuestionIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getMapId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getNextQuestion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getPreviousQuestion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getQuestion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSelectedAnswers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questionId", 
      "optionId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSurveyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSurveyGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getTotalQuestionsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.resetSurvey

- Kind: method
- Signature: (self, mapId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.saveAnswers

- Kind: method
- Signature: (self, questionId, answers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questionId", 
      "answers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.startSurvey

- Kind: method
- Signature: (self, mapId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_manager.MapboxSurveyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_manager.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.QuestionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALTERNATIVE", 
    "IMAGE", 
    "INTERACTIVE_MAP", 
    "MULTIPLE_CHOICE", 
    "TABLE", 
    "TEXT", 
    "UNDEFINED", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.mapbox.mapbox_survey_manager.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.mapbox.mapbox_survey_manager._logger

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

### gui.mapbox.mapbox_survey_manager.findFirst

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

### gui.mapbox.mapbox_survey_manager.findQuestionById

- Kind: function
- Signature: (qId, questions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "qId", 
      "questions"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mapbox.mapbox_survey_manager.first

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

### gui.mapbox.mapbox_survey_manager.getSurvey

- Kind: function
- Signature: (bonusType, surveyId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusType", 
      "surveyId"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 210, 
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

- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings._getValue (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings._readSection (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings._readUserSection (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings._setValue (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.clearCache (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.convert (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getCounters (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getFavorites (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getFilter (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getManualData (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getNotifications (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.rebindKey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setCounters (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setFavorites (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setFilter (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setManualData (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setNotifications (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getAlternative (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getAlternatives (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getConditions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getLinkedQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.isReadyToShow (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.isSyncronizedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.AlternativeQuestion.selectAlternative (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.AlternativeQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.IQuestion (Runtime class __bases__)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__clearSavedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__findQuestionToShow (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__isShownAllQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager._MapboxSurveyManager__processLinkedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.canContinue (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.clearSurvey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.fini (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getCurrentQuestionIdx (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getMapId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getNextQuestion (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getPreviousQuestion (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getQuestion (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSelectedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSurveyData (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getSurveyGroup (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.getTotalQuestionsCount (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.resetSurvey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.saveAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — DECLARES_METHOD → gui.mapbox.mapbox_survey_manager.MapboxSurveyManager.startSurvey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_manager.MapboxSurveyManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_survey_manager.QuestionType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.mapbox.mapbox_survey_manager.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.mapbox.mapbox_survey_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.mapbox.mapbox_survey_manager — IMPORTS → logging (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_manager — IMPORTS → operator (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:49Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 94 relationships.
