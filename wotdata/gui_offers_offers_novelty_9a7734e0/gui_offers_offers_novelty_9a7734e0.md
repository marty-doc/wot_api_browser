# gui.offers.offers_novelty runtime API

- Module: gui.offers.offers_novelty
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:04Z
- Symbols: 153
- Resources: 0

## Runtime symbols

### gui.offers.offers_novelty

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AccountSettings", 
    "Event", 
    "IConnectionManager", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "IOffersNovelty", 
    "OffersNovelty", 
    "VIEWED_OFFERS", 
    "dependency"
  ]
}

### gui.offers.offers_novelty.AccountSettings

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

### gui.offers.offers_novelty.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.AccountSettings", 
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

### gui.offers.offers_novelty.IConnectionManager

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

### gui.offers.offers_novelty.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager", 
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

### gui.offers.offers_novelty.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

### gui.offers.offers_novelty.ILobbyContext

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

### gui.offers.offers_novelty.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

### gui.offers.offers_novelty.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

### gui.offers.offers_novelty.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext", 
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

### gui.offers.offers_novelty.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.offers.offers_novelty.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

### gui.offers.offers_novelty.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.IOffersNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "saveAsSeen"
  ], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.offers.offers_novelty.IOffersNovelty.saveAsSeen

- Kind: method
- Signature: (self, offerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.IOffersNovelty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.OffersNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_OffersNovelty__clearNotActiveOffers", 
    "_OffersNovelty__getViewedOffers", 
    "_OffersNovelty__setViewedOffers", 
    "_OffersNovelty__updateNewOffers", 
    "_OffersNovelty__updateNovelty", 
    "_connMgr", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onConnected", 
    "_onServerSettingsChanged", 
    "_serverSettings", 
    "fini", 
    "init", 
    "noveltyCount", 
    "saveAsSeen", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersNovelty"
  ]
}

### gui.offers.offers_novelty.OffersNovelty._OffersNovelty__clearNotActiveOffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.OffersNovelty._OffersNovelty__getViewedOffers

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.OffersNovelty._OffersNovelty__setViewedOffers

- Kind: method
- Signature: (viewedOffers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "viewedOffers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.OffersNovelty._OffersNovelty__updateNewOffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.OffersNovelty._OffersNovelty__updateNovelty

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.offers.offers_novelty.OffersNovelty._onConnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.offers.offers_novelty.OffersNovelty._onServerSettingsChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.offers.offers_novelty.OffersNovelty._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

### gui.offers.offers_novelty.OffersNovelty.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.OffersNovelty.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.OffersNovelty.noveltyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

### gui.offers.offers_novelty.OffersNovelty.saveAsSeen

- Kind: method
- Signature: (self, offerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.OffersNovelty.setAsSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/offers/offers_novelty.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.offers.offers_novelty.OffersNovelty.showNovelty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

### gui.offers.offers_novelty.VIEWED_OFFERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings._getValue (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings._readSection (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings._readUserSection (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings._setValue (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.clearCache (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.convert (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getCounters (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getFavorites (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getFilter (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getManualData (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getNotifications (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.rebindKey (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setCounters (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setFavorites (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setFilter (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setManualData (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setNotifications (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — DECLARES_METHOD → gui.offers.offers_novelty.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.disconnect (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.isConnected (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_METHOD → gui.offers.offers_novelty.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.areaID (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.databaseID (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.loginName (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — DECLARES_PROPERTY → gui.offers.offers_novelty.IConnectionManager.url (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.clear (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.update (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_METHOD → gui.offers.offers_novelty.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_PROPERTY → gui.offers.offers_novelty.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.offers.offers_novelty.ILobbyContext — DECLARES_PROPERTY → gui.offers.offers_novelty.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.offers.offers_novelty.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.fini (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.init (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.start (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.stop (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_METHOD → gui.offers.offers_novelty.IOffersDataProvider.update (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider — DECLARES_PROPERTY → gui.offers.offers_novelty.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.offers.offers_novelty.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.offers_novelty.IOffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.IOffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersNovelty — INHERITS → skeletons.gui.INovelty (Runtime class __bases__)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty._OffersNovelty__clearNotActiveOffers (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty._OffersNovelty__getViewedOffers (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty._OffersNovelty__setViewedOffers (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty._OffersNovelty__updateNewOffers (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty._OffersNovelty__updateNovelty (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty._onConnected (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty.fini (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty.init (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_METHOD → gui.offers.offers_novelty.OffersNovelty.setAsSeen (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_PROPERTY → gui.offers.offers_novelty.OffersNovelty._serverSettings (Runtime property descriptor)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_PROPERTY → gui.offers.offers_novelty.OffersNovelty.noveltyCount (Runtime property descriptor)
- gui.offers.offers_novelty.OffersNovelty — DECLARES_PROPERTY → gui.offers.offers_novelty.OffersNovelty.showNovelty (Runtime property descriptor)
- gui.offers.offers_novelty.OffersNovelty — INHERITS → skeletons.gui.offers.IOffersNovelty (Runtime class __bases__)
- gui.offers.offers_novelty — IMPORTS → Event (Runtime module namespace reference)
- gui.offers.offers_novelty — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:04Z | runtime_introspection | Read-only REPL inventory: 153 symbols and 153 relationships.
