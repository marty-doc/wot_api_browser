# gui.game_control.battle_matters_controller runtime API

- Module: gui.game_control.battle_matters_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:18Z
- Symbols: 372
- Resources: 0

## Runtime symbols

### gui.game_control.battle_matters_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "BATTLE_MATTERS_COMPENSATION_QUEST_ID", 
    "BATTLE_MATTERS_INTERMEDIATE_QUEST_ID", 
    "BATTLE_MATTERS_QUEST_ID", 
    "BattleMatters", 
    "BattleMattersController", 
    "BattleMattersHintsHelper", 
    "BattleMattersSelectableRewardManager", 
    "BigWorld", 
    "Configs", 
    "Enum", 
    "Event", 
    "EventManager", 
    "IBattleMattersController", 
    "IConnectionManager", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "OrderedDict", 
    "SELECTABLE_BONUS_NAME", 
    "SequenceNumber", 
    "VehiclesBonus", 
    "_BATTLE_MATTERS_UNLOCK_TOKEN", 
    "_BattleMattersProgressWatcher", 
    "_CLIENT_REWARD_IDX", 
    "_FinishState", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_playerEvents", 
    "getIdxFromQuest", 
    "isAllQuestsCompleted", 
    "itertools", 
    "server_settings", 
    "showBattleMattersReward", 
    "time_utils", 
    "typing"
  ]
}

### gui.game_control.battle_matters_controller.ARENA_BONUS_TYPE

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

### gui.game_control.battle_matters_controller.AccountSettings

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

### gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.AccountSettings", 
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

### gui.game_control.battle_matters_controller.BATTLE_MATTERS_COMPENSATION_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_matters_controller.BATTLE_MATTERS_INTERMEDIATE_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_matters_controller.BATTLE_MATTERS_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_matters_controller.BattleMatters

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

### gui.game_control.battle_matters_controller.BattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "_BattleMattersController__addRewards", 
    "_BattleMattersController__battleMattersSelectableRewardMgr", 
    "_BattleMattersController__cachesAreReady", 
    "_BattleMattersController__checkDelayedReward", 
    "_BattleMattersController__connMgr", 
    "_BattleMattersController__eventsCache", 
    "_BattleMattersController__getConfig", 
    "_BattleMattersController__getRewardSequenceNumber", 
    "_BattleMattersController__getVehicleSelectableBonus", 
    "_BattleMattersController__itemsCache", 
    "_BattleMattersController__lobbyContext", 
    "_BattleMattersController__onConnected", 
    "_BattleMattersController__onDisconnected", 
    "_BattleMattersController__saveRewards", 
    "_BattleMattersController__subscribe", 
    "_BattleMattersController__unsubscribe", 
    "_BattleMattersController__update", 
    "_BattleMattersController__updateFinishState", 
    "_checkIsBattleMattersStateChanged", 
    "_getIsEnabled", 
    "_onItemsCacheSync", 
    "_onLobbyServerSettingChanged", 
    "_onServerSettingsChange", 
    "_onSyncCompleted", 
    "_showAward", 
    "_updateBattleMattersQuests", 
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
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "skeletons.gui.battle_matters.IBattleMattersController"
  ]
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__addRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quest", 
      "questsData", 
      "isInPair", 
      "sequenceNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__cachesAreReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__checkDelayedReward

- Kind: method
- Signature: (self, eventIsNeeded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventIsNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getRewardSequenceNumber

- Kind: method
- Signature: (rewardPosition, questsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewardPosition", 
      "questsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getVehicleSelectableBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__saveRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__updateFinishState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._checkIsBattleMattersStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._onItemsCacheSync

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._onLobbyServerSettingChanged

- Kind: method
- Signature: (self, newServerSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newServerSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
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

### gui.game_control.battle_matters_controller.BattleMattersController._onSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._showAward

- Kind: method
- Signature: (rewardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardsDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController._updateBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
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
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (cls, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (cls, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (cls, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController"
}

### gui.game_control.battle_matters_controller.BattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersController", 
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
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleMattersHintsHelper__addHintsListeners", 
    "_BattleMattersHintsHelper__checkHints", 
    "_BattleMattersHintsHelper__getDefaultHints", 
    "_BattleMattersHintsHelper__onAccountBecomeNonPlayer", 
    "_BattleMattersHintsHelper__onAccountBecomePlayer", 
    "_BattleMattersHintsHelper__onDisconnected", 
    "_BattleMattersHintsHelper__onSettingsSyncCompleted", 
    "_BattleMattersHintsHelper__onStateChanged", 
    "_BattleMattersHintsHelper__removeHintsListeners", 
    "_BattleMattersHintsHelper__settingsCache", 
    "_BattleMattersHintsHelper__startHints", 
    "_BattleMattersHintsHelper__stopHints", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__addHintsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__checkHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__getDefaultHints

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onSettingsSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__removeHintsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__startHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__stopHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersHintsHelper.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersHintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_hints.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SINGLE_GIFT_PROCESSOR", 
    "_battleMattersController", 
    "getBonusOffer", 
    "getTabTooltipData", 
    "isFeatureReward"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.getBonusOffer

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.isFeatureReward

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.Configs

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

### gui.game_control.battle_matters_controller.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_matters_controller.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.game_control.battle_matters_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_matters_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.EventManager"
}

### gui.game_control.battle_matters_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.IBattleMattersController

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

### gui.game_control.battle_matters_controller.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController"
}

### gui.game_control.battle_matters_controller.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IBattleMattersController", 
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

### gui.game_control.battle_matters_controller.IConnectionManager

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

### gui.game_control.battle_matters_controller.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager", 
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

### gui.game_control.battle_matters_controller.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IConnectionManager"
}

### gui.game_control.battle_matters_controller.IEventsCache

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

### gui.game_control.battle_matters_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

### gui.game_control.battle_matters_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

### gui.game_control.battle_matters_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

### gui.game_control.battle_matters_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

### gui.game_control.battle_matters_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache", 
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

### gui.game_control.battle_matters_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IEventsCache"
}

### gui.game_control.battle_matters_controller.IItemsCache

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

### gui.game_control.battle_matters_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache"
}

### gui.game_control.battle_matters_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache", 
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

### gui.game_control.battle_matters_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache", 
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

### gui.game_control.battle_matters_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache"
}

### gui.game_control.battle_matters_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache", 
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

### gui.game_control.battle_matters_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache", 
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

### gui.game_control.battle_matters_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.IItemsCache"
}

### gui.game_control.battle_matters_controller.ILobbyContext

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

### gui.game_control.battle_matters_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

### gui.game_control.battle_matters_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext"
}

### gui.game_control.battle_matters_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.ILobbyContext", 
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

### gui.game_control.battle_matters_controller.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.game_control.battle_matters_controller.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.battle_matters_controller.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.SELECTABLE_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_matters_controller.SequenceNumber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FIRST", 
    "LAST", 
    "MIDDLE", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.battle_matters_controller.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.game_control.battle_matters_controller.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehInfo", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehicleInfo", 
      "iconGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BATTLE_MATTERS_UNLOCK_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleMattersProgressWatcher__isValidArenaBonusType", 
    "_BattleMattersProgressWatcher__onBackFromBattle", 
    "_BattleMattersProgressWatcher__onEnterInBattle", 
    "_BattleMattersProgressWatcher__resetBattlesCountWithoutProgress", 
    "_BattleMattersProgressWatcher__wasBattlePlayedToday", 
    "fini", 
    "getBattlesCountWithoutProgress", 
    "isFirstBattleWithoutProgressInSession", 
    "isJustBackFromBattle", 
    "onConnected", 
    "onDisconnected", 
    "onEventsCacheSyncCompleted", 
    "resetFirstBattleWithoutProgressInSessionFlag", 
    "resetJustFromBattleFlag", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__isValidArenaBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__onBackFromBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__onEnterInBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__resetBattlesCountWithoutProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__wasBattlePlayedToday

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.getBattlesCountWithoutProgress

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.isFirstBattleWithoutProgressInSession

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.isJustBackFromBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onEventsCacheSyncCompleted

- Kind: method
- Signature: (self, currentQuest, currentProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentQuest", 
      "currentProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.resetFirstBattleWithoutProgressInSessionFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.resetJustFromBattleFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.updateState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_matters_controller._BattleMattersProgressWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/battle_matters_controller.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller._CLIENT_REWARD_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.battle_matters_controller._FinishState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IS_FINISHED", 
    "IS_NOT_FINISHED", 
    "NOT_INITED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.battle_matters_controller.first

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

### gui.game_control.battle_matters_controller.g_playerEvents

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

### gui.game_control.battle_matters_controller.getIdxFromQuest

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.isAllQuestsCompleted

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quests"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.battle_matters_controller.showBattleMattersReward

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — DECLARES_METHOD → gui.game_control.battle_matters_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.battle_matters_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__addRewards (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__cachesAreReady (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__checkDelayedReward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getConfig (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getRewardSequenceNumber (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__getVehicleSelectableBonus (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__onConnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__onDisconnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__saveRewards (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__subscribe (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__unsubscribe (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__update (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._BattleMattersController__updateFinishState (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._checkIsBattleMattersStateChanged (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._getIsEnabled (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._onItemsCacheSync (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._onLobbyServerSettingChanged (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._onServerSettingsChange (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._onSyncCompleted (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._showAward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController._updateBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.init (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isActive (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isEnabled (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isFinished (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isPaused (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersController.showAwardView (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersController — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.BattleMattersController.progressWatcher (Runtime property descriptor)
- gui.game_control.battle_matters_controller.BattleMattersController — INHERITS → skeletons.gui.battle_matters.IBattleMattersController (Runtime class __bases__)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__addHintsListeners (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__checkHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__getDefaultHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onDisconnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onSettingsSyncCompleted (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__onStateChanged (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__removeHintsListeners (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__startHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper._BattleMattersHintsHelper__stopHints (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersHintsHelper.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersHintsHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.getBonusOffer (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.BattleMattersSelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.game_control.battle_matters_controller.BattleMatters — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.battle_matters_controller.Enum — DECLARES_METHOD → gui.game_control.battle_matters_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.battle_matters_controller.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.EventManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.battle_matters_controller.EventManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.battle_matters_controller.EventManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.battle_matters_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.Event — DECLARES_METHOD → gui.game_control.battle_matters_controller.Event.clear (Runtime class dictionary)
- gui.game_control.battle_matters_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.init (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isActive (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_METHOD → gui.game_control.battle_matters_controller.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IBattleMattersController — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_METHOD → gui.game_control.battle_matters_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IConnectionManager.url (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.IItemsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IItemsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IItemsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IItemsCache — DECLARES_METHOD → gui.game_control.battle_matters_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.battle_matters_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.battle_matters_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_matters_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.battle_matters_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.battle_matters_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.battle_matters_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.clear (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.copy (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.fromkeys (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.items (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.iteritems (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.iterkeys (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.itervalues (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.keys (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.move_to_end (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.pop (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.popitem (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.setdefault (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.update (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — DECLARES_METHOD → gui.game_control.battle_matters_controller.OrderedDict.values (Runtime class dictionary)
- gui.game_control.battle_matters_controller.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.game_control.battle_matters_controller.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.game_control.battle_matters_controller.SequenceNumber — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.compensation (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.format (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — DECLARES_METHOD → gui.game_control.battle_matters_controller.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.game_control.battle_matters_controller.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__isValidArenaBonusType (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__onBackFromBattle (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__onEnterInBattle (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__resetBattlesCountWithoutProgress (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher._BattleMattersProgressWatcher__wasBattlePlayedToday (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.fini (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.getBattlesCountWithoutProgress (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.isFirstBattleWithoutProgressInSession (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.isJustBackFromBattle (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onConnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onDisconnected (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.onEventsCacheSyncCompleted (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.resetFirstBattleWithoutProgressInSessionFlag (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.resetJustFromBattleFlag (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — DECLARES_METHOD → gui.game_control.battle_matters_controller._BattleMattersProgressWatcher.updateState (Runtime class dictionary)
- gui.game_control.battle_matters_controller._BattleMattersProgressWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_matters_controller._FinishState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.battle_matters_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.battle_matters_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.battle_matters_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.battle_matters_controller — IMPORTS → helpers.server_settings (Runtime module namespace reference)
- gui.game_control.battle_matters_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.battle_matters_controller — IMPORTS → itertools (Runtime module namespace reference)
- gui.game_control.battle_matters_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:18Z | runtime_introspection | Read-only REPL inventory: 372 symbols and 367 relationships.
