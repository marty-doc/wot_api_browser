# gui.filters.carousel_filter runtime API

- Module: gui.filters.carousel_filter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:10Z
- Symbols: 161
- Resources: 0

## Runtime symbols

### gui.filters.carousel_filter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AccountSettings", 
    "BasicCriteriesGroup", 
    "BattleReplay", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_CLIENT_1", 
    "CarouselFilter", 
    "CriteriesGroup", 
    "CustomizationCriteriesGroup", 
    "EventCriteriesGroup", 
    "FILTER_KEYS", 
    "GUI_ITEM_TYPE", 
    "ISettingsCore", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "RoleCriteriesGroup", 
    "SessionCarouselFilter", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_LEVELS", 
    "VEHICLE_ROLES_LABELS", 
    "VEHICLE_TAGS", 
    "_CarouselFilter", 
    "_filterDict", 
    "constants", 
    "copy", 
    "dependency", 
    "makeSearchableString", 
    "nations", 
    "typing"
  ]
}

### gui.filters.carousel_filter.AccountSettings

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

### gui.filters.carousel_filter.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.AccountSettings", 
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

### gui.filters.carousel_filter.BasicCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_setClassesCriteria", 
    "_setEarnCrystalsCriteria", 
    "_setEliteAndPremiumCriteria", 
    "_setFavoriteVehicleCriteria", 
    "_setFreeXpReserveCriteria", 
    "_setIGRCriteria", 
    "_setLevelsCriteria", 
    "_setNationsCriteria", 
    "_setRentedCriteria", 
    "_setVehicleNameCriteria", 
    "_setXPBonusCriteria", 
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setClassesCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setEarnCrystalsCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setEliteAndPremiumCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setFavoriteVehicleCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setFreeXpReserveCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setIGRCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setLevelsCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setNationsCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setRentedCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setVehicleNameCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup._setXPBonusCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup.isApplicableFor

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.BasicCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.carousel_filter.CAROUSEL_FILTER_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.carousel_filter.CAROUSEL_FILTER_3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.carousel_filter.CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.carousel_filter.CarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CarouselFilter__getCurrentVehicleClasses", 
    "_CarouselFilter__resetRoles", 
    "_getFromServerStorage", 
    "_saveToServer", 
    "_setCriteriaGroups", 
    "load", 
    "save", 
    "settingsCore", 
    "switch"
  ], 
  "bases": [
    "gui.filters.carousel_filter._CarouselFilter"
  ]
}

### gui.filters.carousel_filter.CarouselFilter._CarouselFilter__getCurrentVehicleClasses

- Kind: method
- Signature: (self, updateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updateDict"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CarouselFilter._CarouselFilter__resetRoles

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CarouselFilter._getFromServerStorage

- Kind: method
- Signature: (self, defaultFilters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultFilters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CarouselFilter._saveToServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CarouselFilter._setCriteriaGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CarouselFilter.switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "save"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "apply", 
    "criteria", 
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.filters.carousel_filter.CriteriesGroup.apply

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CriteriesGroup.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.CriteriesGroup"
}

### gui.filters.carousel_filter.CriteriesGroup.isApplicableFor

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CriteriesGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CustomizationCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_setCanInstallAttachmentsCriteria", 
    "_setOwn3DStyleCriteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.RoleCriteriesGroup"
  ]
}

### gui.filters.carousel_filter.CustomizationCriteriesGroup._setCanInstallAttachmentsCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CustomizationCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CustomizationCriteriesGroup._setOwn3DStyleCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CustomizationCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.CustomizationCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.CustomizationCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.EventCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

### gui.filters.carousel_filter.EventCriteriesGroup.isApplicableFor

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.EventCriteriesGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.EventCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.EventCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.FILTER_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.filters.carousel_filter.GUI_ITEM_TYPE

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

### gui.filters.carousel_filter.ISettingsCore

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

### gui.filters.carousel_filter.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

### gui.filters.carousel_filter.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

### gui.filters.carousel_filter.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

### gui.filters.carousel_filter.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

### gui.filters.carousel_filter.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

### gui.filters.carousel_filter.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore", 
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

### gui.filters.carousel_filter.REQ_CRITERIA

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

### gui.filters.carousel_filter.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA", 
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

### gui.filters.carousel_filter.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA", 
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

### gui.filters.carousel_filter.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA", 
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

### gui.filters.carousel_filter.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA", 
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

### gui.filters.carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA", 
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

### gui.filters.carousel_filter.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA", 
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

### gui.filters.carousel_filter.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA", 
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

### gui.filters.carousel_filter.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.filters.carousel_filter.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.RequestCriteria"
}

### gui.filters.carousel_filter.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.RoleCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_setRolesCriteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.BasicCriteriesGroup"
  ]
}

### gui.filters.carousel_filter.RoleCriteriesGroup._setRolesCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.RoleCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.RoleCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.RoleCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.SessionCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "filterDefaults", 
    "isDefault", 
    "load", 
    "reset", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter._CarouselFilter"
  ]
}

### gui.filters.carousel_filter.SessionCarouselFilter.filterDefaults

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.SessionCarouselFilter"
}

### gui.filters.carousel_filter.SessionCarouselFilter.isDefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.SessionCarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keys"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.SessionCarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.SessionCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.SessionCarouselFilter.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.SessionCarouselFilter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "keys", 
      "exceptions", 
      "save"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.SessionCarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter.SessionCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.filters.carousel_filter.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.filters.carousel_filter._CarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_updateCriteriesGroups", 
    "apply", 
    "clear", 
    "criteria", 
    "filterDefaults", 
    "get", 
    "getFilters", 
    "isDefault", 
    "load", 
    "reset", 
    "save", 
    "setDisabledUpdateCriteries", 
    "switch", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.filters.carousel_filter._CarouselFilter._updateCriteriesGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.apply

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "save"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

### gui.filters.carousel_filter._CarouselFilter.filterDefaults

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

### gui.filters.carousel_filter._CarouselFilter.get

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.getFilters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keys"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.isDefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keys"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "keys", 
      "exceptions", 
      "save"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.setDisabledUpdateCriteries

- Kind: method
- Signature: (self, disabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "disabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "save"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._CarouselFilter.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "params", 
      "save"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter._filterDict

- Kind: function
- Signature: (dictionary, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dictionary", 
      "keys"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.carousel_filter.makeSearchableString

- Kind: function
- Signature: (inputString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "inputString"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 482, 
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

- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings._getValue (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings._readSection (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings._readUserSection (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings._setValue (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.clearCache (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.convert (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getCounters (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getFavorites (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getFilter (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getManualData (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getNotifications (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.rebindKey (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setCounters (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setFavorites (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setFilter (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setManualData (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setNotifications (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — DECLARES_METHOD → gui.filters.carousel_filter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setClassesCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setEarnCrystalsCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setEliteAndPremiumCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setFavoriteVehicleCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setFreeXpReserveCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setIGRCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setLevelsCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setNationsCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setRentedCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setVehicleNameCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup._setXPBonusCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.BasicCriteriesGroup.update (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup — INHERITS → gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.filters.carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.CarouselFilter._CarouselFilter__getCurrentVehicleClasses (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.CarouselFilter._CarouselFilter__resetRoles (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.CarouselFilter._getFromServerStorage (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.CarouselFilter._saveToServer (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.CarouselFilter._setCriteriaGroups (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.CarouselFilter.load (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.CarouselFilter.save (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.CarouselFilter.switch (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter — INHERITS → gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- gui.filters.carousel_filter.CriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.CriteriesGroup.apply (Runtime class dictionary)
- gui.filters.carousel_filter.CriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.CriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.filters.carousel_filter.CriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.CriteriesGroup.update (Runtime class dictionary)
- gui.filters.carousel_filter.CriteriesGroup — DECLARES_PROPERTY → gui.filters.carousel_filter.CriteriesGroup.criteria (Runtime property descriptor)
- gui.filters.carousel_filter.CriteriesGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.CustomizationCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.CustomizationCriteriesGroup._setCanInstallAttachmentsCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.CustomizationCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.CustomizationCriteriesGroup._setOwn3DStyleCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.CustomizationCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.CustomizationCriteriesGroup.update (Runtime class dictionary)
- gui.filters.carousel_filter.CustomizationCriteriesGroup — INHERITS → gui.filters.carousel_filter.RoleCriteriesGroup (Runtime class __bases__)
- gui.filters.carousel_filter.EventCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.EventCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.filters.carousel_filter.EventCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.EventCriteriesGroup.update (Runtime class dictionary)
- gui.filters.carousel_filter.EventCriteriesGroup — INHERITS → gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.filters.carousel_filter.FILTER_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.applySetting (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.applySettings (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.clear (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.fini (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.getSetting (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.init (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.packSettings (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_METHOD → gui.filters.carousel_filter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_PROPERTY → gui.filters.carousel_filter.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_PROPERTY → gui.filters.carousel_filter.ISettingsCore.isReady (Runtime property descriptor)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_PROPERTY → gui.filters.carousel_filter.ISettingsCore.options (Runtime property descriptor)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_PROPERTY → gui.filters.carousel_filter.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.filters.carousel_filter.ISettingsCore — DECLARES_PROPERTY → gui.filters.carousel_filter.ISettingsCore.storages (Runtime property descriptor)
- gui.filters.carousel_filter.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.carousel_filter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.carousel_filter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.carousel_filter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.carousel_filter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.carousel_filter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.carousel_filter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.RequestCriteria — DECLARES_METHOD → gui.filters.carousel_filter.RequestCriteria.getConditions (Runtime class dictionary)
- gui.filters.carousel_filter.RequestCriteria — DECLARES_METHOD → gui.filters.carousel_filter.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.filters.carousel_filter.RequestCriteria — DECLARES_METHOD → gui.filters.carousel_filter.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.filters.carousel_filter.RequestCriteria — DECLARES_PROPERTY → gui.filters.carousel_filter.RequestCriteria.conditions (Runtime property descriptor)
- gui.filters.carousel_filter.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.RoleCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.RoleCriteriesGroup._setRolesCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.RoleCriteriesGroup — DECLARES_METHOD → gui.filters.carousel_filter.RoleCriteriesGroup.update (Runtime class dictionary)
- gui.filters.carousel_filter.RoleCriteriesGroup — INHERITS → gui.filters.carousel_filter.BasicCriteriesGroup (Runtime class __bases__)
- gui.filters.carousel_filter.SessionCarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.SessionCarouselFilter.isDefault (Runtime class dictionary)
- gui.filters.carousel_filter.SessionCarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.SessionCarouselFilter.load (Runtime class dictionary)
- gui.filters.carousel_filter.SessionCarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.SessionCarouselFilter.reset (Runtime class dictionary)
- gui.filters.carousel_filter.SessionCarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter.SessionCarouselFilter.save (Runtime class dictionary)
- gui.filters.carousel_filter.SessionCarouselFilter — DECLARES_PROPERTY → gui.filters.carousel_filter.SessionCarouselFilter.filterDefaults (Runtime property descriptor)
- gui.filters.carousel_filter.SessionCarouselFilter — INHERITS → gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- gui.filters.carousel_filter.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.filters.carousel_filter.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter._updateCriteriesGroups (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.apply (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.clear (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.get (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.getFilters (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.isDefault (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.load (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.reset (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.save (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.setDisabledUpdateCriteries (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.switch (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_METHOD → gui.filters.carousel_filter._CarouselFilter.update (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_PROPERTY → gui.filters.carousel_filter._CarouselFilter.criteria (Runtime property descriptor)
- gui.filters.carousel_filter._CarouselFilter — DECLARES_PROPERTY → gui.filters.carousel_filter._CarouselFilter.filterDefaults (Runtime property descriptor)
- gui.filters.carousel_filter._CarouselFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.filters.carousel_filter — IMPORTS → constants (Runtime module namespace reference)
- gui.filters.carousel_filter — IMPORTS → copy (Runtime module namespace reference)
- gui.filters.carousel_filter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.filters.carousel_filter — IMPORTS → nations (Runtime module namespace reference)
- gui.filters.carousel_filter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:10Z | runtime_introspection | Read-only REPL inventory: 161 symbols and 160 relationships.
