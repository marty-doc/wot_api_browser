# gui.IngameSoundNotifications runtime API

- Module: gui.IngameSoundNotifications
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:20Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### gui.IngameSoundNotifications

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "ComplexSoundNotifications", 
    "Event", 
    "IngameSoundNotifications", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_VO", 
    "LOG_WARNING", 
    "Math", 
    "ResMgr", 
    "SOUND", 
    "SoundGroups", 
    "TimeDeltaMeter", 
    "VSE", 
    "WWISE", 
    "_ENABLE_VO_LOGS", 
    "_SUBTITLES_END_MARKER", 
    "_SUBTITLE_PREFIX", 
    "absolute_import", 
    "importlib", 
    "isPlayerAvatar", 
    "namedtuple", 
    "partial", 
    "randrange", 
    "viewitems"
  ]
}

### gui.IngameSoundNotifications.AccountSettings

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

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings", 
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

### gui.IngameSoundNotifications.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.IngameSoundNotifications.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.IngameSoundNotifications.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.IngameSoundNotifications.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.ComplexSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "RTPC_EXT_SPG_SIGHT", 
    "SPG_DISTANT_THREAT_SOUND", 
    "_ComplexSoundNotifications__endSoundCallback", 
    "destroy", 
    "notifyEnemySPGShotSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.IngameSoundNotifications.ComplexSoundNotifications._ComplexSoundNotifications__endSoundCallback

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.ComplexSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.ComplexSoundNotifications.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.ComplexSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.ComplexSoundNotifications.notifyEnemySPGShotSound

- Kind: method
- Signature: (self, distToTarget, shooterPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.ComplexSoundNotifications", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "distToTarget", 
      "shooterPosition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "PlayingEvent", 
    "QueueItem", 
    "_IngameSoundNotifications__CIRCUMSTANCES_PATH", 
    "_IngameSoundNotifications__DEFAULT_LIFETIME", 
    "_IngameSoundNotifications__EVENTS_PATH", 
    "_IngameSoundNotifications__TICK_DELAY", 
    "_IngameSoundNotifications__checkLifetime", 
    "_IngameSoundNotifications__checkPause", 
    "_IngameSoundNotifications__importVSEContextClass", 
    "_IngameSoundNotifications__onTimeWarpStart", 
    "_IngameSoundNotifications__playDelayed", 
    "_IngameSoundNotifications__playFX", 
    "_IngameSoundNotifications__playFirstFromQueue", 
    "_IngameSoundNotifications__readConfigs", 
    "_IngameSoundNotifications__resetDelayedCallbacks", 
    "_IngameSoundNotifications__tick", 
    "_IngameSoundNotifications__tickGroup", 
    "_hideSubtitle", 
    "_showSubtitle", 
    "_soundMarkerHandler", 
    "clear", 
    "clearQueue", 
    "destroy", 
    "enableFX", 
    "enableVoices", 
    "getCircumstanceIndex", 
    "getCircumstanceInfo", 
    "getEventInfo", 
    "getFirstQueueEvent", 
    "getPlayingEventData", 
    "isCategoryEnabled", 
    "isPlaying", 
    "log", 
    "onNotificationBegins", 
    "play", 
    "playNextQueueEvent", 
    "replayLastQueueEvent", 
    "setCircumstanceGroupWeight", 
    "setCircumstanceWeight", 
    "setEventCooldown", 
    "setEventPriority", 
    "setRemapping", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkLifetime

- Kind: method
- Signature: (self, queueItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkPause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__importVSEContextClass

- Kind: method
- Signature: (contextPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "contextPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__onTimeWarpStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playDelayed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "eventName", 
      "vehicleID", 
      "checkFn", 
      "position", 
      "boundVehicleID", 
      "callbackIDHolder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFX

- Kind: method
- Signature: (self, eventName, vehicleID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventName", 
      "vehicleID", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFirstFromQueue

- Kind: method
- Signature: (self, queueNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__readConfigs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__resetDelayedCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tickGroup

- Kind: method
- Signature: (group, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "group", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._hideSubtitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._showSubtitle

- Kind: method
- Signature: (self, subtitle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subtitle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications._soundMarkerHandler

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.clearQueue

- Kind: method
- Signature: (self, queueNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.enableFX

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.enableVoices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnabled", 
      "clearQueues"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceIndex

- Kind: method
- Signature: (self, circGroup, circName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "circGroup", 
      "circName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceInfo

- Kind: method
- Signature: (self, circIndex, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "circIndex", 
      "parameter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.getEventInfo

- Kind: method
- Signature: (self, eventName, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "parameter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.getFirstQueueEvent

- Kind: method
- Signature: (self, queueNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.getPlayingEventData

- Kind: method
- Signature: (self, queueNum, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "queueNum", 
      "parameter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.isCategoryEnabled

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.isPlaying

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.log

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.onNotificationBegins

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vo", 
      "vehicleID", 
      "checkFn", 
      "position", 
      "boundVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.playNextQueueEvent

- Kind: method
- Signature: (self, queueNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.replayLastQueueEvent

- Kind: method
- Signature: (self, queueNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceGroupWeight

- Kind: method
- Signature: (self, groupName, weight, hold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "groupName", 
      "weight", 
      "hold"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceWeight

- Kind: method
- Signature: (self, circIndex, weight, hold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "circIndex", 
      "weight", 
      "hold"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.setEventCooldown

- Kind: method
- Signature: (self, eventName, cooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "cooldown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.setEventPriority

- Kind: method
- Signature: (self, eventName, priority, hold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventName", 
      "priority", 
      "hold"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.setRemapping

- Kind: method
- Signature: (self, remap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "remap"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.IngameSoundNotifications.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.IngameSoundNotifications.LOG_ERROR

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
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.IngameSoundNotifications.LOG_VO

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
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/IngameSoundNotifications.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.IngameSoundNotifications.LOG_WARNING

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

### gui.IngameSoundNotifications.SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.IngameSoundNotifications.TimeDeltaMeter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.IngameSoundNotifications.TimeDeltaMeter.measureDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.TimeDeltaMeter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications._ENABLE_VO_LOGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.IngameSoundNotifications._SUBTITLES_END_MARKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.IngameSoundNotifications._SUBTITLE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.IngameSoundNotifications.isPlayerAvatar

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
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.namedtuple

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

### gui.IngameSoundNotifications.partial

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

### gui.IngameSoundNotifications.randrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "start", 
      "stop", 
      "step", 
      "_int", 
      "_maxwidth"
    ], 
    "code_flags": 8259, 
    "defaults": [
      "", 
      "1", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.IngameSoundNotifications.viewitems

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

- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._getValue (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._readSection (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._readUserSection (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._setValue (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.clearCache (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.convert (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getCounters (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getFavorites (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getFilter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getManualData (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getNotifications (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.rebindKey (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setCounters (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setFavorites (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setFilter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setManualData (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setNotifications (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer.destroy (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.IngameSoundNotifications.ComplexSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.ComplexSoundNotifications._ComplexSoundNotifications__endSoundCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.ComplexSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.ComplexSoundNotifications.destroy (Runtime class dictionary)
- gui.IngameSoundNotifications.ComplexSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.ComplexSoundNotifications.notifyEnemySPGShotSound (Runtime class dictionary)
- gui.IngameSoundNotifications.ComplexSoundNotifications — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkLifetime (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkPause (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__importVSEContextClass (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__onTimeWarpStart (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playDelayed (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFX (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFirstFromQueue (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__readConfigs (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__resetDelayedCallbacks (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tick (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tickGroup (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._hideSubtitle (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._showSubtitle (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._soundMarkerHandler (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.clear (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.clearQueue (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.destroy (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.enableFX (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.enableVoices (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceIndex (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceInfo (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.getEventInfo (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.getFirstQueueEvent (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.getPlayingEventData (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.isCategoryEnabled (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.isPlaying (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.log (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.onNotificationBegins (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.play (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.playNextQueueEvent (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.replayLastQueueEvent (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceGroupWeight (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceWeight (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.setEventCooldown (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.setEventPriority (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.setRemapping (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.start (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.IngameSoundNotifications.IngameSoundNotifications — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.IngameSoundNotifications.SOUND — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.IngameSoundNotifications.TimeDeltaMeter — DECLARES_METHOD → gui.IngameSoundNotifications.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- gui.IngameSoundNotifications.TimeDeltaMeter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → Event (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → Math (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → VSE (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → WWISE (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → importlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:20Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 119 relationships.
