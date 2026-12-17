# GrinchAccountSettings runtime API

- Module: GrinchAccountSettings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:25Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### GrinchAccountSettings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "BANNER_SEEN", 
    "_GRINCH_KEY", 
    "absolute_import", 
    "getSettings", 
    "isBannerSeen", 
    "setBannerSeen", 
    "setSettings"
  ]
}

### GrinchAccountSettings.AccountSettings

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

### GrinchAccountSettings.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings", 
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

### GrinchAccountSettings.BANNER_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchAccountSettings._GRINCH_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchAccountSettings.getSettings

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchAccountSettings.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchAccountSettings.isBannerSeen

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
    "filename": "grinch/scripts/client/GrinchAccountSettings.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchAccountSettings.setBannerSeen

- Kind: function
- Signature: (seen=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "grinch/scripts/client/GrinchAccountSettings.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchAccountSettings.setSettings

- Kind: function
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchAccountSettings.py", 
    "first_line": 22, 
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

- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._getValue (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._readSection (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._readUserSection (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._setValue (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.clearCache (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.convert (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getBattleHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getCounters (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getFavorites (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getFilter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getFilterDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getManualData (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getNewbieHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getNotifications (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getUIFlag (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.isCleanPC (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.rebindKey (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setBattleHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setCounters (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setFavorites (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setFilter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setManualData (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setNewbieHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setNotifications (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setUIFlag (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:25Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 56 relationships.
