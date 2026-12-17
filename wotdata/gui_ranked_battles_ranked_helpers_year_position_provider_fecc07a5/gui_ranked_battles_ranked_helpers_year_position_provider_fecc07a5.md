# gui.ranked_battles.ranked_helpers.year_position_provider runtime API

- Module: gui.ranked_battles.ranked_helpers.year_position_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:24Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_helpers.year_position_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "IItemsCache", 
    "IWebController", 
    "ONE_MINUTE", 
    "RANKED_YEAR_POSITION", 
    "RankedYearPositionCtx", 
    "RankedYearPositionProvider", 
    "YEAR_STRIPE_CLIENT_TOKEN", 
    "YEAR_STRIPE_SERVER_TOKEN", 
    "_POSITION_SYNC_TIME", 
    "_WEB_AVAILABLE_SYNC_TIME", 
    "_logger", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "isPlayerAccount", 
    "logging"
  ]
}

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings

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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache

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

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache"
}

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache"
}

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache"
}

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController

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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_helpers.year_position_provider.RANKED_YEAR_POSITION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/contexts.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/contexts.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/contexts.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/contexts.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider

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

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__getInvokeDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__hasServerFinalToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__invoke

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._setFakePosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider"
}

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider", 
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

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.yearPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider"
}

### gui.ranked_battles.ranked_helpers.year_position_provider.YEAR_STRIPE_CLIENT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.ranked_helpers.year_position_provider.YEAR_STRIPE_SERVER_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.ranked_helpers.year_position_provider._POSITION_SYNC_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_helpers.year_position_provider._WEB_AVAILABLE_SYNC_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_helpers.year_position_provider._logger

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

### gui.ranked_battles.ranked_helpers.year_position_provider.adisp_process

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

### gui.ranked_battles.ranked_helpers.year_position_provider.isPlayerAccount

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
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

- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._getValue (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._readSection (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._readUserSection (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._setValue (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearCache (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.convert (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getCounters (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFavorites (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilter (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getManualData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNotifications (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.rebindKey (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setCounters (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setFavorites (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setFilter (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setManualData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setNotifications (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.fini (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.init (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.update (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.items (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.waitForSync (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.addListener (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.changeState (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.fini (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getAccountProfile (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanCommonData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanDbID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanDossier (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getLimits (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getStateID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getWebRequester (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.init (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.invalidate (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isAvailable (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isLoggedOn (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.login (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.onStateUpdated (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.removeListener (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.requestUsers (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.resyncLogin (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.sendRequest (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.start (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.stop (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isStarted (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.getRequestType (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isCaching (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isClanSyncRequired (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__getInvokeDelay (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__hasServerFinalToken (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__invoke (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._setFakePosition (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.start (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.stop (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.isStarted (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.yearPosition (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.year_position_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.ranked_battles.ranked_helpers.year_position_provider — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.year_position_provider — IMPORTS → constants (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.year_position_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.year_position_provider — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:24Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 111 relationships.
