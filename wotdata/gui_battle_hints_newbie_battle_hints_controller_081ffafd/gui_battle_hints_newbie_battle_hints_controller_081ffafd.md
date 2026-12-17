# gui.battle_hints.newbie_battle_hints_controller runtime API

- Module: gui.battle_hints.newbie_battle_hints_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:53Z
- Symbols: 169
- Resources: 0

## Runtime symbols

### gui.battle_hints.newbie_battle_hints_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AccountSettings", 
    "BattleReplay", 
    "GAME", 
    "IConnectionManager", 
    "IItemsCache", 
    "INewbieBattleHintsController", 
    "ISettingsCache", 
    "ISettingsCore", 
    "LOG_WARNING", 
    "NEWBIE_HISTORY_MAX_BATTLES", 
    "NEWBIE_SETTINGS_MAX_BATTLES", 
    "NewbieBattleHintsController", 
    "NewbieBattleHintsHistory", 
    "NewbieClientHintModel", 
    "NewbieHintsShownUILogger", 
    "VariableState", 
    "_COMPLETED", 
    "_LOCKED", 
    "_MISSING", 
    "_PREFS_NAME", 
    "_ctrlLogger", 
    "_historyLogger", 
    "battleHintsModelsMgr", 
    "condition", 
    "configSchema", 
    "dependency", 
    "g_playerEvents", 
    "getLogger", 
    "hintSchema", 
    "typing"
  ]
}

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings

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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.AccountSettings", 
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

### gui.battle_hints.newbie_battle_hints_controller.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager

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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager", 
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

### gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IConnectionManager"
}

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache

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

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache"
}

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache"
}

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.IItemsCache"
}

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "getDisplayCount", 
    "isEnabled", 
    "isUserSettingEnabled", 
    "resetHistory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.getDisplayCount

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isUserSettingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.resetHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache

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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCache"
}

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore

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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore"
}

### gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.ISettingsCore", 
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

### gui.battle_hints.newbie_battle_hints_controller.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NEWBIE_HISTORY_MAX_BATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_hints.newbie_battle_hints_controller.NEWBIE_SETTINGS_MAX_BATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_settings", 
    "_settingsCache", 
    "fini", 
    "getDisplayCount", 
    "isEnabled", 
    "isUserSettingEnabled", 
    "resetHistory"
  ], 
  "bases": [
    "skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController"
  ]
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.getDisplayCount

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.isUserSettingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.resetHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_battlesCount", 
    "_close", 
    "_connectionMgr", 
    "_create", 
    "_enabled", 
    "_history", 
    "_isCompleted", 
    "_itemsCache", 
    "_load", 
    "_onDisconnected", 
    "_onItemsCacheUpdated", 
    "_update", 
    "_updated", 
    "destroy", 
    "getDisplayCount", 
    "ifEnabled", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._isCompleted

- Kind: method
- Signature: (modelsMgr, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modelsMgr", 
      "history"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "<decorator-gen>", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._onDisconnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._onItemsCacheUpdated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._update

- Kind: method
- Signature: (self, battleHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleHint"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.getDisplayCount

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "<decorator-gen>", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.ifEnabled

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "<decorator-gen>", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newbieHintsCtrl", 
    "canBeShown", 
    "validate"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintModel"
  ]
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel.canBeShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "historyStorage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/hints/battle/schemas/newbie.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/newbie.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_hint", 
    "_onHintHide", 
    "_onHintShown", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger._onHintHide

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger", 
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

### gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger._onHintShown

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger", 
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

### gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/newbie_hints/loggers.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/newbie_hints/loggers.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.VariableState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_description"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_hints.newbie_battle_hints_controller._COMPLETED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.battle_hints.newbie_battle_hints_controller._PREFS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_hints.newbie_battle_hints_controller._ctrlLogger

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

### gui.battle_hints.newbie_battle_hints_controller._historyLogger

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

### gui.battle_hints.newbie_battle_hints_controller.condition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "attributeName", 
      "logFunc", 
      "logStack"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_hints.newbie_battle_hints_controller.g_playerEvents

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

### gui.battle_hints.newbie_battle_hints_controller.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/newbie.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.convert (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IConnectionManager.url (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IItemsCache.fini (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IItemsCache.init (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.IItemsCache.update (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IItemsCache.items (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.fini (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.getDisplayCount (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isEnabled (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isUserSettingEnabled (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.resetHistory (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.clear (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.delSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.fini (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getSectionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getSetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.getVersion (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.init (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.isSynced (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setSectionSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.setVersion (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.update (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.settings (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.ISettingsCache.waitForSync (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.init (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.options (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — DECLARES_PROPERTY → gui.battle_hints.newbie_battle_hints_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_hints.newbie_battle_hints_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.fini (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.getDisplayCount (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.isEnabled (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.isUserSettingEnabled (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController.resetHistory (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsController — INHERITS → skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._close (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._create (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._isCompleted (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._load (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._onDisconnected (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._onItemsCacheUpdated (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory._update (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.destroy (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.getDisplayCount (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.ifEnabled (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory.reset (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieBattleHintsHistory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel.canBeShown (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel.validate (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieClientHintModel — INHERITS → hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger._onHintHide (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger._onHintShown (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger.finalize (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger — DECLARES_METHOD → gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger.initialize (Runtime class dictionary)
- gui.battle_hints.newbie_battle_hints_controller.NewbieHintsShownUILogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller.VariableState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.newbie_battle_hints_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_hints.newbie_battle_hints_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_hints.newbie_battle_hints_controller — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_hints.newbie_battle_hints_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_hints.newbie_battle_hints_controller — IMPORTS → hints.battle.manager (Runtime module namespace reference)
- gui.battle_hints.newbie_battle_hints_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:53Z | runtime_introspection | Read-only REPL inventory: 169 symbols and 165 relationships.
