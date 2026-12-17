# gui.prebattle_hints.newbie_controller runtime API

- Module: gui.prebattle_hints.newbie_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:12Z
- Symbols: 163
- Resources: 0

## Runtime symbols

### gui.prebattle_hints.newbie_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "BATTLES_TYPES", 
    "GAME", 
    "IConnectionManager", 
    "IItemsCache", 
    "INewbiePrebattleHintsController", 
    "IPrebattleHintsController", 
    "IS_NEWBIE_MAX_BATTLES", 
    "ISettingsCache", 
    "ISettingsCore", 
    "NewbieHintModel", 
    "NewbiePrebattleHintsController", 
    "SETTINGS_SECTIONS", 
    "_COMPLETED_DISPLAY_COUNT", 
    "_DISABLE_HISTORY_THRESHOLD", 
    "_PREFS_CONFIRMATION", 
    "_PREFS_DISPLAY_COUNT", 
    "_PREFS_NAME", 
    "_logger", 
    "configSchema", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getLogger", 
    "hintSchema", 
    "random", 
    "showPrebattleHintsConfirmWindow", 
    "typing"
  ]
}

### gui.prebattle_hints.newbie_controller.AccountSettings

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

### gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.AccountSettings", 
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

### gui.prebattle_hints.newbie_controller.GAME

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

### gui.prebattle_hints.newbie_controller.IConnectionManager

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

### gui.prebattle_hints.newbie_controller.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager", 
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

### gui.prebattle_hints.newbie_controller.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IConnectionManager"
}

### gui.prebattle_hints.newbie_controller.IItemsCache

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

### gui.prebattle_hints.newbie_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache"
}

### gui.prebattle_hints.newbie_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache", 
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

### gui.prebattle_hints.newbie_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache", 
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

### gui.prebattle_hints.newbie_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache"
}

### gui.prebattle_hints.newbie_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache", 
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

### gui.prebattle_hints.newbie_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache", 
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

### gui.prebattle_hints.newbie_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.IItemsCache"
}

### gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fini", 
    "isEnabled", 
    "onConfirmationWindowShown"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
  ]
}

### gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.onConfirmationWindowShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.addControlStrategy

- Kind: method
- Signature: (self, arenaBonusType, strategy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaBonusType", 
      "strategy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.IPrebattleHintsController.removeControlStrategy

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.IS_NEWBIE_MAX_BATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prebattle_hints.newbie_controller.ISettingsCache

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

### gui.prebattle_hints.newbie_controller.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

### gui.prebattle_hints.newbie_controller.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCache"
}

### gui.prebattle_hints.newbie_controller.ISettingsCore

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

### gui.prebattle_hints.newbie_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

### gui.prebattle_hints.newbie_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

### gui.prebattle_hints.newbie_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

### gui.prebattle_hints.newbie_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

### gui.prebattle_hints.newbie_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore"
}

### gui.prebattle_hints.newbie_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.ISettingsCore", 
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

### gui.prebattle_hints.newbie_controller.NewbieHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_reprArgs", 
    "displayOrder", 
    "isEnabledFor"
  ], 
  "bases": [
    "hints_common.prebattle.schemas.BaseHintModel"
  ]
}

### gui.prebattle_hints.newbie_controller.NewbieHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbieHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/newbie/schemas.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbieHintModel.isEnabledFor

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbieHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/newbie/schemas.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_NewbiePrebattleHintsController__connMgr", 
    "_NewbiePrebattleHintsController__hintsCtrl", 
    "_NewbiePrebattleHintsController__isUserSettingEnabled", 
    "_NewbiePrebattleHintsController__itemsCache", 
    "_NewbiePrebattleHintsController__onDisconnected", 
    "_NewbiePrebattleHintsController__onItemsCacheSynced", 
    "_NewbiePrebattleHintsController__onLobbyInited", 
    "_NewbiePrebattleHintsController__setDefaultPrefs", 
    "_NewbiePrebattleHintsController__settings", 
    "_NewbiePrebattleHintsController__settingsCache", 
    "fini", 
    "getHintToShow", 
    "hasHintToShow", 
    "isEnabled", 
    "onConfirmationWindowShown", 
    "onShowHintsWindowSuccess"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController"
  ]
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__isUserSettingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onItemsCacheSynced

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onLobbyInited

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__setDefaultPrefs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.getHintToShow

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.hasHintToShow

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.onConfirmationWindowShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.SETTINGS_SECTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.prebattle_hints.newbie_controller._COMPLETED_DISPLAY_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prebattle_hints.newbie_controller._DISABLE_HISTORY_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prebattle_hints.newbie_controller._PREFS_CONFIRMATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prebattle_hints.newbie_controller._PREFS_DISPLAY_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prebattle_hints.newbie_controller._PREFS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prebattle_hints.newbie_controller._logger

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

### gui.prebattle_hints.newbie_controller.getLogger

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.newbie_controller.hintSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints_common.prebattle.newbie.schemas.NewbieHintSchema"
}

### gui.prebattle_hints.newbie_controller.showPrebattleHintsConfirmWindow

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

- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.convert (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IConnectionManager.url (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.IItemsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IItemsCache.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IItemsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IItemsCache.init (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IItemsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IItemsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IItemsCache.update (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IItemsCache — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IItemsCache — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IItemsCache.items (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IItemsCache — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.onConfirmationWindowShown (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController — INHERITS → skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IPrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IPrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IPrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IPrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IPrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.IPrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.IPrebattleHintsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.clear (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.delSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.getSectionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.getSetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.getVersion (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.init (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.isSynced (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.setSectionSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.setSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.setVersion (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCache.update (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.ISettingsCache.settings (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCache — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.ISettingsCache.waitForSync (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.init (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.ISettingsCore.options (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCore — DECLARES_PROPERTY → gui.prebattle_hints.newbie_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.prebattle_hints.newbie_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.NewbieHintModel — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbieHintModel._reprArgs (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbieHintModel — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbieHintModel.isEnabledFor (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbieHintModel — INHERITS → hints_common.prebattle.schemas.BaseHintModel (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__isUserSettingEnabled (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onDisconnected (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onItemsCacheSynced (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onLobbyInited (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController._NewbiePrebattleHintsController__setDefaultPrefs (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.getHintToShow (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.hasHintToShow (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.onConfirmationWindowShown (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.newbie_controller.NewbiePrebattleHintsController — INHERITS → skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller.SETTINGS_SECTIONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prebattle_hints.newbie_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prebattle_hints.newbie_controller — EXPOSES_RUNTIME_INSTANCE → hints_common.prebattle.newbie.schemas.NewbieHintSchema (Instance found in module global namespace)
- gui.prebattle_hints.newbie_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.prebattle_hints.newbie_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prebattle_hints.newbie_controller — IMPORTS → random (Runtime module namespace reference)
- gui.prebattle_hints.newbie_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:12Z | runtime_introspection | Read-only REPL inventory: 163 symbols and 158 relationships.
