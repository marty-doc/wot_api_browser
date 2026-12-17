# gui.prb_control.entities.e_sport.unit.entity runtime API

- Module: gui.prb_control.entities.e_sport.unit.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:13Z
- Symbols: 239
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.e_sport.unit.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "ESportActionsHandler", 
    "ESportBrowserEntity", 
    "ESportBrowserEntryPoint", 
    "ESportEntity", 
    "ESportEntryPoint", 
    "ESportIntroEntity", 
    "ESportIntroEntry", 
    "FUNCTIONAL_FLAG", 
    "IUnitIntroListener", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "REQ_CRITERIA", 
    "SELECTED_INTRO_VEHICLES_FIELD", 
    "SelectResult", 
    "UnitAutoSearchHandler", 
    "UnitBrowserEntity", 
    "UnitBrowserEntryPoint", 
    "UnitEntity", 
    "UnitEntryPoint", 
    "UnitIntroEntity", 
    "UnitIntroEntryPoint", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "prb_getters", 
    "settings"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings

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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings", 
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

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ESportActionsHandler__onKickedFromQueue", 
    "clear", 
    "execute", 
    "executeInit", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler._ESportActionsHandler__onKickedFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/actions_handler.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/actions_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.execute

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler", 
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

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.executeInit

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/actions_handler.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.showGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/actions_handler.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnit", 
    "_loadUnit", 
    "_showWindow", 
    "_unloadUnit", 
    "getIntroType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._getUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._loadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._showWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._unloadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity.getIntroType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.ESportEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createActionsHandler"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.ESportEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_loadUnit", 
    "_showWindow", 
    "_unloadUnit", 
    "acceptSearch", 
    "declineSearch", 
    "doAutoSearch", 
    "doSelectAction", 
    "fini", 
    "getSelectedVehicles", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "resetPlayerState", 
    "setSelectedVehicles"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitIntroEntity"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._loadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._showWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._unloadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.acceptSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.declineSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.doAutoSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.getSelectedVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "useAll"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.setSelectedVehicles

- Kind: method
- Signature: (self, section, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onUnitAutoSearchFinished", 
    "onUnitAutoSearchStarted", 
    "onUnitAutoSearchSuccess", 
    "onUnitBrowserErrorReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchStarted

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchSuccess

- Kind: method
- Signature: (self, acceptDelta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "acceptDelta"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitBrowserErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.LOG_ERROR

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

### gui.prb_control.entities.e_sport.unit.entity.LOG_WARNING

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

### gui.prb_control.entities.e_sport.unit.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA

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

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA", 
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

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA", 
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

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA", 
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

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA", 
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

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA", 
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

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA", 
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

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA", 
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

### gui.prb_control.entities.e_sport.unit.entity.SELECTED_INTRO_VEHICLES_FIELD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.entities.e_sport.unit.entity.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.SelectResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.SelectResult"
}

### gui.prb_control.entities.e_sport.unit.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.SelectResult"
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "accept", 
    "decline", 
    "fini", 
    "getAcceptDelta", 
    "getTimeLeftInSearch", 
    "init", 
    "initEvents", 
    "isInSearch", 
    "start", 
    "stop", 
    "unitBrowser_onErrorReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.accept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.decline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.getAcceptDelta

- Kind: method
- Signature: (self, acceptDeadlineUTC)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "acceptDeadlineUTC"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.getTimeLeftInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDescrs"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.unitBrowser_onErrorReceived

- Kind: method
- Signature: (self, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "errorCode", 
      "errorStr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canKeepMode", 
    "getBrowser", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.getBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "_addClientUnitListeners", 
    "_assign", 
    "_buildPermissions", 
    "_clearVehicle", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createRequestProcessor", 
    "_createRosterSettings", 
    "_createVehicelsWatcher", 
    "_doStartBattleRequest", 
    "_doStopBattleRequest", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getTimeLeftInIdle", 
    "_isInCoolDown", 
    "_reassign", 
    "_removeClientUnitListeners", 
    "_resetPlayerReadiness", 
    "_setReady", 
    "_setVehicle", 
    "_switchActionsValidator", 
    "_switchRosterSettings", 
    "_unassign", 
    "addListener", 
    "assign", 
    "changeComment", 
    "changeDivision", 
    "changeOpened", 
    "closeSlot", 
    "doAction", 
    "doAutoSearch", 
    "doBattleQueue", 
    "doLeadershipNotificationShown", 
    "exitFromQueue", 
    "fini", 
    "getCandidates", 
    "getCensoredComment", 
    "getComment", 
    "getConfirmDialogMeta", 
    "getCooldownTime", 
    "getExtra", 
    "getFlags", 
    "getID", 
    "getMembers", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayers", 
    "getReadyStates", 
    "getRoster", 
    "getRosterType", 
    "getShowLeadershipNotification", 
    "getSlotState", 
    "getStats", 
    "getUnit", 
    "getVehiclesInfo", 
    "giveLeadership", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "invite", 
    "isDynamic", 
    "isInQueue", 
    "isPlayerJoined", 
    "isVehiclesReadyToBattle", 
    "kick", 
    "leave", 
    "lock", 
    "rejoin", 
    "resetPlayerReadiness", 
    "resetPlayerState", 
    "restore", 
    "setPlayerReady", 
    "setReserve", 
    "setRostersSlots", 
    "setVehicle", 
    "setVehicleList", 
    "showGUI", 
    "togglePlayerReadyAction", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerAdded", 
    "unit_onUnitPlayerInfoChanged", 
    "unit_onUnitPlayerProfileVehicleChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitPlayerVehDictChanged", 
    "unit_onUnitPlayersListChanged", 
    "unit_onUnitReadyMaskChanged", 
    "unit_onUnitRosterChanged", 
    "unit_onUnitSearchFlagsChanged", 
    "unit_onUnitSettingChanged", 
    "unit_onUnitSizeChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged", 
    "validateLevels"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitEntity"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._addClientUnitListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "roles", 
      "flags", 
      "isCurrentPlayer", 
      "isPlayerReady", 
      "hasLockedState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._clearVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createCooldownManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createVehicelsWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._doStartBattleRequest

- Kind: method
- Signature: (self, ctx, flags, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "flags", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._doStopBattleRequest

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getRequestHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getTimeLeftInIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._isInCoolDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestType", 
      "callback", 
      "coolDown"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._reassign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._removeClientUnitListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._resetPlayerReadiness

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._setReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._switchActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._switchRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._unassign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeDivision

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeOpened

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.closeSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doAutoSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "userFilterFlags"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doLeadershipNotificationShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCandidates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCensoredComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCooldownTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getExtra

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getMembers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPlayers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getReadyStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getRosterType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getShowLeadershipNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getSlotState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "safe"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getVehiclesInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.giveLeadership

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.invite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isVehiclesReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.kick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.lock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.resetPlayerReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setRostersSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.togglePlayerReadyAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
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

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitFlagsChanged

- Kind: method
- Signature: (self, prevFlags, nextFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevFlags", 
      "nextFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerAdded

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitReadyMaskChanged

- Kind: method
- Signature: (self, prevMask, nextMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevMask", 
      "nextMask"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "opCode", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehInvID", 
      "vehTypeCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.validateLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_doCreate", 
    "create", 
    "join", 
    "select", 
    "setAccountsToInvite"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgr", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.setAccountsToInvite

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountsToInvite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.entity.UnitIntroEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.UnitIntroEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
  ]
}

### gui.prb_control.entities.e_sport.unit.entity.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.prb_control.entities.e_sport.unit.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings._getValue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings._readSection (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings._readUserSection (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings._setValue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearCache (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.convert (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getCounters (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFavorites (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getManualData (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNotifications (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.rebindKey (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setCounters (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setFavorites (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setFilter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setManualData (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setNotifications (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler._ESportActionsHandler__onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.showGUI (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler — INHERITS → gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._getUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._showWindow (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitBrowserEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._showWindow (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.acceptSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.declineSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.getSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.setSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntry — INHERITS → gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchSuccess (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitBrowserErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.e_sport.unit.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.e_sport.unit.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.accept (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.decline (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.getAcceptDelta (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.getTimeLeftInSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.initEvents (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.isInSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.start (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.stop (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.unitBrowser_onErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.getBrowser (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._assign (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._clearVehicle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getRequestHandlers (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._reassign (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._setReady (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._setVehicle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._switchActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._switchRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity._unassign (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.addListener (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeComment (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeDivision (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeOpened (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.closeSlot (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCensoredComment (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getComment (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCooldownTime (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getExtra (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getFlags (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getMembers (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getReadyStates (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getRoster (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getRosterType (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getSlotState (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getStats (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.giveLeadership (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.invite (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isDynamic (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.kick (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.lock (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setReserve (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setRostersSlots (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setVehicleList (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntity.validateLevels (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitIntroEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitIntroEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.entity — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.entity — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:13Z | runtime_introspection | Read-only REPL inventory: 239 symbols and 236 relationships.
