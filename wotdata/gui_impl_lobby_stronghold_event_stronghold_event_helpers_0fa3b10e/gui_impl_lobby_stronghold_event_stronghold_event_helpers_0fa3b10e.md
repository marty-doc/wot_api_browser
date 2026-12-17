# gui.impl.lobby.stronghold_event.stronghold_event_helpers runtime API

- Module: gui.impl.lobby.stronghold_event.stronghold_event_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:18Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.impl.lobby.stronghold_event.stronghold_event_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "Any", 
    "DEFAULT_EVENT_NAME", 
    "Optional", 
    "StrongholdEvent", 
    "TYPE_CHECKING", 
    "_logger", 
    "g_clanCache", 
    "getSettings", 
    "getStrongholdEventEnabled", 
    "getStrongholdEventName", 
    "isStrongholdEventBannerAvailable", 
    "logging", 
    "setSettings"
  ]
}

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings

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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.DEFAULT_EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.StrongholdEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FIRST_BANNER_ENTERING_MADE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.stronghold_event.stronghold_event_helpers._logger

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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "defaultValue"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_helpers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.getStrongholdEventEnabled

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

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.getStrongholdEventName

- Kind: function
- Signature: (useDefault=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "useDefault"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_helpers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.isStrongholdEventBannerAvailable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_helpers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.setSettings

- Kind: function
- Signature: (settingName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_helpers.py", 
    "first_line": 51, 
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

- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.StrongholdEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:18Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 60 relationships.
