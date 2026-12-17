# gui.game_control.achievements_controller runtime API

- Module: gui.game_control.achievements_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:14Z
- Symbols: 182
- Resources: 0

## Runtime symbols

### gui.game_control.achievements_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS", 
    "ALLOWED_ACHIEVEMENT_TYPES", 
    "AccountSettings", 
    "AchievementsController", 
    "AdvancedAchievementsSettingsManager", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "IAchievementsController", 
    "IItemsCache", 
    "IS_NEEDED_SHOW_HINT_ACHIEVEMENT_CATALOG", 
    "MAIN_ADVANCED_ACHIEVEMENTS_PAGE_VISITED", 
    "PREV_ACHIEVEMENT_SCORE", 
    "PREV_CATEGORY_LIST_DATA", 
    "PREV_PLAYER_COLLECTION_PROGRESS", 
    "PREV_TROPHY_COUNT", 
    "ROOT_ACHIEVEMENT_IDS", 
    "SEEN_TROPHIES_ADVANCED_ACHIEVEMENTS", 
    "SYS_MESSAGE_TYPE", 
    "UNSEEN_ADVANCED_ACHIEVEMENTS", 
    "absolute_import", 
    "g_clientUpdateManager", 
    "g_messengerEvents", 
    "getters", 
    "iteritems", 
    "replace_none_kwargs", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.game_control.achievements_controller.ADVANCED_ACHIEVEMENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.achievements_controller.AccountSettings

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

### gui.game_control.achievements_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AccountSettings", 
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

### gui.game_control.achievements_controller.AchievementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_AchievementsController__addUnseenAdvancedAchievements", 
    "_AchievementsController__dossierUpdateCallBack", 
    "_AchievementsController__getAdvancedAchievementsData", 
    "_AchievementsController__getDossierDescr", 
    "_AchievementsController__invalidateCache", 
    "_AchievementsController__onChatMessageReceived", 
    "_AchievementsController__updateCachedProgress", 
    "_AchievementsController__updateCachedScore", 
    "_AchievementsController__updateCachedTrophiesAchievements", 
    "_getEvents", 
    "fini", 
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onLobbyInited", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IAchievementsController", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__addUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__dossierUpdateCallBack

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__getAdvancedAchievementsData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__getDossierDescr

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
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

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__invalidateCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__onChatMessageReceived

- Kind: method
- Signature: (self, *ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedTrophiesAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getAchievementByID

- Kind: method
- Signature: (self, achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementID", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getCurrentScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getPrevCategoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getPrevPlayerCollectionProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getPrevTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getTotalAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getTotalUnseenAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getTrophiesAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getTrophiesAchievementsScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getUnseenAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.initUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.onLobbyInited

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.seeUnseenAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.seeUnseenTrophiesAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.setMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.setPrevCategoryData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.setPrevPlayerCollectionProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.setPrevTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AchievementsController.setShowHint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_AdvancedAchievementsSettingsManager__settings", 
    "addSeenTrophiesAdvancedAchievements", 
    "addUnseenAdvancedAchievements", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getUnseenAdvancedAchievements", 
    "seeUnseenAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.addSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory, unseenSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "unseenSet"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.addUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory, unseenSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "unseenSet"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevCategoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevPlayerCollectionProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.seeUnseenAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, seen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "seen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevCategoryData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevPlayerCollectionProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setShowHint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_controller.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.Event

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

### gui.game_control.achievements_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.Event", 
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

### gui.game_control.achievements_controller.EventManager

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

### gui.game_control.achievements_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.EventManager", 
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

### gui.game_control.achievements_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_controller.EventManager"
}

### gui.game_control.achievements_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.EventManager", 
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

### gui.game_control.achievements_controller.EventsHandler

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

### gui.game_control.achievements_controller.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler", 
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

### gui.game_control.achievements_controller.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler", 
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

### gui.game_control.achievements_controller.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler", 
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

### gui.game_control.achievements_controller.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler", 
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

### gui.game_control.achievements_controller.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler", 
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

### gui.game_control.achievements_controller.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.EventsHandler", 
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

### gui.game_control.achievements_controller.IAchievementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onNewAchievementsEarned", 
    "onUnseenAchievementsUpdate", 
    "onUpdate", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.achievements_controller.IAchievementsController.getAchievementByID

- Kind: method
- Signature: (self, achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementID", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getCurrentScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getPrevCategoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getPrevPlayerCollectionProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getPrevTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getTotalAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getTrophiesAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getTrophiesAchievementsScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getUnseenAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.initUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.seeUnseenAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.setPrevCategoryData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.setPrevPlayerCollectionProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.setPrevTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IAchievementsController.setShowHint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_controller.IItemsCache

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

### gui.game_control.achievements_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_controller.IItemsCache"
}

### gui.game_control.achievements_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IItemsCache", 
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

### gui.game_control.achievements_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IItemsCache", 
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

### gui.game_control.achievements_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_controller.IItemsCache"
}

### gui.game_control.achievements_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IItemsCache", 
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

### gui.game_control.achievements_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_controller.IItemsCache", 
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

### gui.game_control.achievements_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_controller.IItemsCache"
}

### gui.game_control.achievements_controller.IS_NEEDED_SHOW_HINT_ACHIEVEMENT_CATALOG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.achievements_controller.MAIN_ADVANCED_ACHIEVEMENTS_PAGE_VISITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.achievements_controller.PREV_ACHIEVEMENT_SCORE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.achievements_controller.PREV_CATEGORY_LIST_DATA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.achievements_controller.PREV_PLAYER_COLLECTION_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.achievements_controller.PREV_TROPHY_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.achievements_controller.SEEN_TROPHIES_ADVANCED_ACHIEVEMENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.achievements_controller.UNSEEN_ADVANCED_ACHIEVEMENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.achievements_controller.g_clientUpdateManager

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

### gui.game_control.achievements_controller.iteritems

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

### gui.game_control.achievements_controller.replace_none_kwargs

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

### gui.game_control.achievements_controller.viewitems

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

### gui.game_control.achievements_controller.viewvalues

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

- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — DECLARES_METHOD → gui.game_control.achievements_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.achievements_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController._AchievementsController__addUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController._AchievementsController__dossierUpdateCallBack (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController._AchievementsController__getAdvancedAchievementsData (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController._AchievementsController__getDossierDescr (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController._AchievementsController__invalidateCache (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController._AchievementsController__onChatMessageReceived (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController._AchievementsController__updateCachedTrophiesAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController._getEvents (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.fini (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getAchievementByID (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getCurrentScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getTotalScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getTrophiesAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.onLobbyInited (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.setPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.setPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.AchievementsController.setShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.AchievementsController — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.game_control.achievements_controller.AchievementsController — INHERITS → skeletons.gui.game_control.IAchievementsController (Runtime class __bases__)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.addSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.addUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.setShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.start (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — DECLARES_METHOD → gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager.stop (Runtime class dictionary)
- gui.game_control.achievements_controller.AdvancedAchievementsSettingsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_controller.EventManager — DECLARES_METHOD → gui.game_control.achievements_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.achievements_controller.EventManager — DECLARES_METHOD → gui.game_control.achievements_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.achievements_controller.EventManager — DECLARES_PROPERTY → gui.game_control.achievements_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.achievements_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_controller.EventsHandler — DECLARES_METHOD → gui.game_control.achievements_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler — DECLARES_METHOD → gui.game_control.achievements_controller.EventsHandler._getEvents (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler — DECLARES_METHOD → gui.game_control.achievements_controller.EventsHandler._getListeners (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler — DECLARES_METHOD → gui.game_control.achievements_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler — DECLARES_METHOD → gui.game_control.achievements_controller.EventsHandler._subscribe (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler — DECLARES_METHOD → gui.game_control.achievements_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.game_control.achievements_controller.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_controller.Event — DECLARES_METHOD → gui.game_control.achievements_controller.Event.clear (Runtime class dictionary)
- gui.game_control.achievements_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getAchievementByID (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getCurrentScore (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getTotalScore (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_controller.IAchievementsController.setShowHint (Runtime class dictionary)
- gui.game_control.achievements_controller.IAchievementsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.achievements_controller.IItemsCache — DECLARES_METHOD → gui.game_control.achievements_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.achievements_controller.IItemsCache — DECLARES_METHOD → gui.game_control.achievements_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.achievements_controller.IItemsCache — DECLARES_METHOD → gui.game_control.achievements_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.achievements_controller.IItemsCache — DECLARES_METHOD → gui.game_control.achievements_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.achievements_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.achievements_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.achievements_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.achievements_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.achievements_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.achievements_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.achievements_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.achievements_controller.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.achievements_controller — IMPORTS → advanced_achievements_client.getters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:14Z | runtime_introspection | Read-only REPL inventory: 182 symbols and 171 relationships.
