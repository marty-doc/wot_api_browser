# gui.limited_ui.lui_rules_storage runtime API

- Module: gui.limited_ui.lui_rules_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:25Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### gui.limited_ui.lui_rules_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "EnumItem", 
    "Enumeration", 
    "ISettingsCore", 
    "LUI_RULES", 
    "LuiRuleTypes", 
    "RulesStorageMaker", 
    "SequenceIDGenerator", 
    "_LimitedUIRule", 
    "_LimitedUIRules", 
    "_POSTPONED_RULES_DELAY", 
    "_SERVER_SETTINGS_BLOCK_BITS", 
    "_logger", 
    "defaultdict", 
    "dependency", 
    "listitems", 
    "logging", 
    "namedtuple", 
    "parseExpression", 
    "typing"
  ]
}

### gui.limited_ui.lui_rules_storage.AccountSettings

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

### gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings", 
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

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.EnumItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EnumItem__index", 
    "_EnumItem__name", 
    "index", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_rules_storage.EnumItem.index

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.EnumItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.EnumItem.name

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.EnumItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.Enumeration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<member '__doc__' of 'Enumeration' objects>

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_rules_storage.Enumeration._Enumeration__appendEnumItem

- Kind: method
- Signature: (self, idx, enumItem, instance, uniqueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "enumItem", 
      "instance", 
      "uniqueNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.Enumeration._Enumeration__appendEnumItems

- Kind: method
- Signature: (self, enumList, instance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.Enumeration.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.Enumeration.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.Enumeration.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.Enumeration.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.Enumeration.of

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.ISettingsCore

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

### gui.limited_ui.lui_rules_storage.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

### gui.limited_ui.lui_rules_storage.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

### gui.limited_ui.lui_rules_storage.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

### gui.limited_ui.lui_rules_storage.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

### gui.limited_ui.lui_rules_storage.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

### gui.limited_ui.lui_rules_storage.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore", 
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

### gui.limited_ui.lui_rules_storage.LuiRuleTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMMON", 
    "NOVICE", 
    "PERMANENT", 
    "VERSIONED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.limited_ui.lui_rules_storage.RulesStorageMaker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RulesStorageMaker__makeRuleData", 
    "_RulesStorageMaker__makeRules", 
    "_RulesStorageMaker__makeRulesData", 
    "_RulesStorageMaker__normalizeRuleItem", 
    "makeStorage", 
    "updateStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRuleData

- Kind: method
- Signature: (idGen, expressionStr, message, ruleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "idGen", 
      "expressionStr", 
      "message", 
      "ruleType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRules

- Kind: method
- Signature: (cls, rawRulesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rawRulesData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRulesData

- Kind: method
- Signature: (cls, ruleType, rules, idGen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ruleType", 
      "rules", 
      "idGen"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__normalizeRuleItem

- Kind: method
- Signature: (cls, data, rulesIDs, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "data", 
      "rulesIDs", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.RulesStorageMaker.makeStorage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rawRulesData"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.RulesStorageMaker.updateStorage

- Kind: method
- Signature: (cls, storage, rawRulesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "storage", 
      "rawRulesData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.SequenceIDGenerator"
}

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.SequenceIDGenerator"
}

### gui.limited_ui.lui_rules_storage._LimitedUIRule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.limited_ui.lui_rules_storage._LimitedUIRule"
  ]
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_LimitedUIRules__clearStoredVersionedRules", 
    "_LimitedUIRules__getServerRuleStorageInfo", 
    "_LimitedUIRules__hasPostponedRules", 
    "_LimitedUIRules__isClientRuleCompleted", 
    "_LimitedUIRules__isServerRuleCompleted", 
    "_LimitedUIRules__settingsCore", 
    "_LimitedUIRules__storePostponedRulesByDelay", 
    "clear", 
    "clearPostponedRulesCallback", 
    "completeRule", 
    "completeRules", 
    "getRule", 
    "getRulesIDs", 
    "getRulesIDsByTypes", 
    "getSysMessage", 
    "getTokens", 
    "hasRule", 
    "hasRules", 
    "hasRulesByTypes", 
    "isCompleted", 
    "storePostponedRules", 
    "updateRules"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__clearStoredVersionedRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__getServerRuleStorageInfo

- Kind: method
- Signature: (rule)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rule"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__hasPostponedRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__isClientRuleCompleted

- Kind: method
- Signature: (ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__isServerRuleCompleted

- Kind: method
- Signature: (self, rule)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rule"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__storePostponedRulesByDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.clearPostponedRulesCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.completeRules

- Kind: method
- Signature: (self, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.getRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.getRulesIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.getRulesIDsByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.getSysMessage

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.getTokens

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.isCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.storePostponedRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._LimitedUIRules.updateRules

- Kind: method
- Signature: (self, rules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rules"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_rules_storage.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage._POSTPONED_RULES_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.limited_ui.lui_rules_storage._SERVER_SETTINGS_BLOCK_BITS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.limited_ui.lui_rules_storage._logger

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

### gui.limited_ui.lui_rules_storage.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.limited_ui.lui_rules_storage.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_rules_storage.namedtuple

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

### gui.limited_ui.lui_rules_storage.parseExpression

- Kind: function
- Signature: (condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 209, 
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

- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings._getValue (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings._readSection (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings._readUserSection (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings._setValue (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.clearCache (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.convert (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getCounters (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getFavorites (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getFilter (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getManualData (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getNotifications (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.rebindKey (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setCounters (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setFavorites (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setFilter (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setManualData (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setNotifications (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.EnumItem — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.EnumItem.index (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.EnumItem — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.EnumItem.name (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.EnumItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.Enumeration — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.Enumeration.all (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.Enumeration.inject (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.Enumeration.keys (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.Enumeration.lookup (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.Enumeration.of (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.applySetting (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.applySettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.clear (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.fini (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.getSetting (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.init (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.packSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_PROPERTY → gui.limited_ui.lui_rules_storage.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_PROPERTY → gui.limited_ui.lui_rules_storage.ISettingsCore.isReady (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_PROPERTY → gui.limited_ui.lui_rules_storage.ISettingsCore.options (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_PROPERTY → gui.limited_ui.lui_rules_storage.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore — DECLARES_PROPERTY → gui.limited_ui.lui_rules_storage.ISettingsCore.storages (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.LuiRuleTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRuleData (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRulesData (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__normalizeRuleItem (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.RulesStorageMaker.makeStorage (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.RulesStorageMaker.updateStorage (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.SequenceIDGenerator.max (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator — DECLARES_METHOD → gui.limited_ui.lui_rules_storage.SequenceIDGenerator.next (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator — DECLARES_PROPERTY → gui.limited_ui.lui_rules_storage.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator — DECLARES_PROPERTY → gui.limited_ui.lui_rules_storage.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__clearStoredVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__getServerRuleStorageInfo (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__hasPostponedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__isClientRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__isServerRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__storePostponedRulesByDelay (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.clear (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.clearPostponedRulesCallback (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.completeRule (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.completeRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.getRule (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.getRulesIDs (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.getRulesIDsByTypes (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.getSysMessage (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.getTokens (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRule (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRulesByTypes (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.isCompleted (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.storePostponedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — DECLARES_METHOD → gui.limited_ui.lui_rules_storage._LimitedUIRules.updateRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage._LimitedUIRule — INHERITS → gui.limited_ui.lui_rules_storage._LimitedUIRule (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.limited_ui.lui_rules_storage — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.limited_ui.lui_rules_storage — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.limited_ui.lui_rules_storage — IMPORTS → logging (Runtime module namespace reference)
- gui.limited_ui.lui_rules_storage — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:25Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 139 relationships.
