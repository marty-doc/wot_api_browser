# fun_random.gui.game_control.fun_random_controller runtime API

- Module: fun_random.gui.game_control.fun_random_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:31Z
- Symbols: 246
- Resources: 0

## Runtime symbols

### fun_random.gui.game_control.fun_random_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AccountSettings", 
    "DEFAULT_SETTINGS_KEY", 
    "FUNCTIONAL_FLAG", 
    "FUN_EVENT_ID_KEY", 
    "FUN_GAME_PARAMS_KEY", 
    "FUN_RANDOM_LAST_PRESET", 
    "FunHiddenVehicles", 
    "FunModeConfigurationProvider", 
    "FunNotifications", 
    "FunProgressions", 
    "FunRandomConfig", 
    "FunRandomController", 
    "FunSubModesHolder", 
    "FunSubModesInfo", 
    "FunSubscription", 
    "IFunRandomController", 
    "IGlobalListener", 
    "ILobbyContext", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "SELECTOR_BATTLE_TYPES", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "isOnlyFunRandomVehicle", 
    "notifyCaller", 
    "setBattleTypeAsUnknown", 
    "typing"
  ]
}

### fun_random.gui.game_control.fun_random_controller.AccountSettings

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

### fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings", 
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

### fun_random.gui.game_control.fun_random_controller.DEFAULT_SETTINGS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.game_control.fun_random_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.game_control.fun_random_controller.FUN_EVENT_ID_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.game_control.fun_random_controller.FUN_GAME_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.game_control.fun_random_controller.FUN_RANDOM_LAST_PRESET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FunHiddenVehicles__itemsCache", 
    "_FunHiddenVehicles__onSelectVehicleInHangar", 
    "fini", 
    "startVehiclesListening", 
    "stopVehiclesListening", 
    "updateCurrentVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunHiddenVehicles", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles._FunHiddenVehicles__onSelectVehicleInHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles", 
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

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_hidden_vehicles.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.startVehiclesListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_hidden_vehicles.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.stopVehiclesListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_hidden_vehicles.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.updateCurrentVehicle

- Kind: method
- Signature: (self, desiredSubMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "desiredSubMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_hidden_vehicles.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CONFIGURATION_SCHEMA", 
    "_EMPTY_CONFIGURATION_PATH", 
    "_UNDEFINED_ASSETS_PACK_PATH", 
    "_getRuntimeConfiguration", 
    "getConfigurationModel"
  ], 
  "bases": [
    "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
  ]
}

### fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider._getRuntimeConfiguration

- Kind: method
- Signature: (self, settings, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/providers/fun_mode_configuration.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/providers/fun_mode_configuration.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_FunNotifications__clearNotificationsQueue", 
    "_FunNotifications__defineSubModesStates", 
    "_FunNotifications__getNotificationsTimer", 
    "_FunNotifications__gui", 
    "_FunNotifications__isModeSelectorOpen", 
    "_FunNotifications__processNotifications", 
    "_FunNotifications__processNotificationsQueue", 
    "_FunNotifications__pushNotification", 
    "_FunNotifications__systemMessages", 
    "addToQueue", 
    "clear", 
    "fini", 
    "isNotificationsAllowed", 
    "isNotificationsEnabled", 
    "markSeenAsFrozen", 
    "pushNotification", 
    "startNotificationPushing", 
    "stopNotificationPushing", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunNotifications", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__clearNotificationsQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__defineSubModesStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__getNotificationsTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__isModeSelectorOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__processNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__processNotificationsQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__pushNotification

- Kind: method
- Signature: (notifications, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "notifications"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications.addToQueue

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications.isNotificationsAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications.isNotificationsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications.markSeenAsFrozen

- Kind: method
- Signature: (controller, subModesToAction, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "controller", 
      "subModesToAction"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications.pushNotification

- Kind: method
- Signature: (notifications, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "notifications"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications.startNotificationPushing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications.stopNotificationPushing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunNotifications.updateSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_FunProgressions__buildActiveProgression", 
    "_FunProgressions__buildProgression", 
    "_FunProgressions__eventsCache", 
    "_FunProgressions__invalidateProgressions", 
    "_FunProgressions__invokeProgressionEvent", 
    "_FunProgressions__itemsCache", 
    "_FunProgressions__onEventsSyncCompleted", 
    "_FunProgressions__onProgressionTick", 
    "_FunProgressions__onProgressionUpdate", 
    "_FunProgressions__onTokensUpdate", 
    "_FunProgressions__recalculateProgressionTimer", 
    "clear", 
    "fini", 
    "getActiveProgression", 
    "getProgressionTimer", 
    "getSettings", 
    "isProgressionExecutor", 
    "startProgressListening", 
    "stopProgressListening", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunProgressions", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__buildActiveProgression

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__buildProgression

- Kind: method
- Signature: (self, pConfig, isFirst, isLast, quests, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pConfig", 
      "isFirst", 
      "isLast", 
      "quests", 
      "tokens"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__invalidateProgressions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__invokeProgressionEvent

- Kind: method
- Signature: (self, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onEventsSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onProgressionTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onProgressionUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__recalculateProgressionTimer

- Kind: method
- Signature: (self, quests, newProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quests", 
      "newProgression"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions.getActiveProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions.getProgressionTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions.isProgressionExecutor

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions.startProgressListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions.stopProgressListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunProgressions.updateSettings

- Kind: method
- Signature: (self, progressionSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FunRandomConfig__filterAllowedFields", 
    "_FunRandomConfig__packMetaProgressionConfig", 
    "_FunRandomConfig__packSubModesConfigs", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunRandomConfig"
  ]
}

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__filterAllowedFields

- Kind: method
- Signature: (cls, data, allowedFields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "allowedFields"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__packMetaProgressionConfig

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__packSubModesConfigs

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_FunRandomController__clearListening", 
    "_FunRandomController__createFunConfigurationProvider", 
    "_FunRandomController__doSelectPrbAction", 
    "_FunRandomController__getSubSystems", 
    "_FunRandomController__lobbyContext", 
    "_FunRandomController__onServerSettingsChanged", 
    "_FunRandomController__onServerSettingsUpdate", 
    "_FunRandomController__storeFunRandomPreset", 
    "_FunRandomController__updateFunRandomSettings", 
    "fini", 
    "getAssetsPointer", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunRandomController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__clearListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__createFunConfigurationProvider

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__doSelectPrbAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__getSubSystems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__onServerSettingsUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__storeFunRandomPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__updateFunRandomSettings

- Kind: method
- Signature: (self, prevSettings, newSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevSettings", 
      "newSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.getAssetsPointer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onLobbyInited

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "trustedSource"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.FunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_FunSubModesHolder__createSubModes", 
    "_FunSubModesHolder__destroySubModes", 
    "_FunSubModesHolder__invalidateSubModes", 
    "_FunSubModesHolder__invokeSubModesEvent", 
    "_FunSubModesHolder__invokeSubModesMethod", 
    "_FunSubModesHolder__onSubModeEvent", 
    "_FunSubModesHolder__setDesiredSubMode", 
    "clear", 
    "fini", 
    "getBattleSubMode", 
    "getBattleSubModeID", 
    "getDesiredSubMode", 
    "getDesiredSubModeID", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesIDs", 
    "setDesiredSubModeID", 
    "startNotification", 
    "stopNotification", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubModesHolder"
  ]
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__createSubModes

- Kind: method
- Signature: (controller, subModesToAction, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "controller", 
      "subModesToAction"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__destroySubModes

- Kind: method
- Signature: (controller, subModesToAction, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "controller", 
      "subModesToAction"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invalidateSubModes

- Kind: method
- Signature: (controller, subModesToAction, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "controller", 
      "subModesToAction"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invokeSubModesEvent

- Kind: method
- Signature: (controller, subModesToAction, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "controller", 
      "subModesToAction"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invokeSubModesMethod

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__onSubModeEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "subModeID", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__setDesiredSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "isFlush"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getBattleSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getDesiredSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getDesiredSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubMode

- Kind: method
- Signature: (self, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubModesIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "trustedSource"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.updateSettings

- Kind: method
- Signature: (self, prevSettings, newSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevSettings", 
      "newSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "getEventEndDate", 
    "getLeftTimeToPrimeTimesEnd", 
    "getPerformanceAlertGroup", 
    "getPrimeTimesForDay", 
    "getSubModesStatus", 
    "getTimeLeftUntilCycleSequenceFinish", 
    "isAvailable", 
    "isEntryPointAvailable"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubModesInfo"
  ]
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getEventEndDate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "subModesIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "subModes"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getPerformanceAlertGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedTime", 
      "groupIdentical"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModesIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getTimeLeftUntilCycleSequenceFinish

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.isEntryPointAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubscription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunSubscription__addSubModesListener", 
    "addListener", 
    "clear", 
    "fini", 
    "handleEvent", 
    "removeListener", 
    "resume", 
    "startCoreNotifications", 
    "suspend"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubscription"
  ]
}

### fun_random.gui.game_control.fun_random_controller.FunSubscription._FunSubscription__addSubModesListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly", 
      "withTicks"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_subscription.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubscription.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "FunEventScope.DEFAULT"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_subscription.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubscription.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_subscription.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubscription.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_subscription.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubscription.handleEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "FunEventScope.DEFAULT"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_subscription.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubscription.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "FunEventScope.DEFAULT"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_subscription.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubscription.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_subscription.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubscription.startCoreNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_subscription.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.FunSubscription.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_subscription.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "desiredSubModeID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "trustedSource"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

### fun_random.gui.game_control.fun_random_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### fun_random.gui.game_control.fun_random_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.ILobbyContext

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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext", 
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

### fun_random.gui.game_control.fun_random_controller.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.game_control.fun_random_controller.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.game_control.fun_random_controller.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.game_control.fun_random_controller.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.adisp_process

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

### fun_random.gui.game_control.fun_random_controller.isOnlyFunRandomVehicle

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/gui_items/vehicle.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.notifyCaller

- Kind: function
- Signature: (callback, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "callback", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.game_control.fun_random_controller.setBattleTypeAsUnknown

- Kind: function
- Signature: (bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/SelectorBattleTypesUtils.py", 
    "first_line": 13, 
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

- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles._FunHiddenVehicles__onSelectVehicleInHangar (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.startVehiclesListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.stopVehiclesListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.updateCurrentVehicle (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles — INHERITS → skeletons.gui.game_control.IFunHiddenVehicles (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider — INHERITS → fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__clearNotificationsQueue (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__defineSubModesStates (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__getNotificationsTimer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__isModeSelectorOpen (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__processNotifications (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__processNotificationsQueue (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__pushNotification (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications.addToQueue (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications.clear (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications.isNotificationsAllowed (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications.isNotificationsEnabled (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications.markSeenAsFrozen (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications.pushNotification (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications.startNotificationPushing (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications.stopNotificationPushing (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunNotifications.updateSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunNotifications — INHERITS → skeletons.gui.game_control.IFunNotifications (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__buildActiveProgression (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__buildProgression (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__invalidateProgressions (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__invokeProgressionEvent (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onEventsSyncCompleted (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onProgressionTick (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onProgressionUpdate (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onTokensUpdate (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__recalculateProgressionTimer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions.clear (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions.getActiveProgression (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions.getProgressionTimer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions.getSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions.isProgressionExecutor (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions.startProgressListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions.stopProgressListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunProgressions.updateSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunProgressions — INHERITS → skeletons.gui.game_control.IFunProgressions (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__filterAllowedFields (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__packMetaProgressionConfig (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__packSubModesConfigs (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomConfig.defaults (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomConfig.replace (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig — INHERITS → fun_random.helpers.server_settings._FunRandomConfig (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__clearListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__createFunConfigurationProvider (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__doSelectPrbAction (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__getSubSystems (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__onServerSettingsChanged (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__onServerSettingsUpdate (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__storeFunRandomPreset (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__updateFunRandomSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.onAccountBecomeNonPlayer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.onAccountBecomePlayer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.onAvatarBecomePlayer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.onDisconnected (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.onLobbyInited (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.onLobbyStarted (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.FunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.FunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.FunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.FunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.FunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.FunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunRandomController — INHERITS → skeletons.gui.game_control.IFunRandomController (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__createSubModes (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__destroySubModes (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invalidateSubModes (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invokeSubModesEvent (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invokeSubModesMethod (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__onSubModeEvent (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__setDesiredSubMode (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.clear (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getBattleSubModeID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubMode (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubModes (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubModesIDs (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.startNotification (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.stopNotification (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.updateSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder — INHERITS → skeletons.gui.game_control.IFunSubModesHolder (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getEventEndDate (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getPrimeTimesForDay (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getTimeLeftUntilCycleSequenceFinish (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.isAvailable (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo — INHERITS → skeletons.gui.game_control.IFunSubModesInfo (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunSubscription — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubscription._FunSubscription__addSubModesListener (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubscription.addListener (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubscription.clear (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubscription.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubscription.handleEvent (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubscription.removeListener (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubscription.resume (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubscription.startCoreNotifications (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.FunSubscription.suspend (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription — INHERITS → skeletons.gui.game_control.IFunSubscription (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.clear (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.update (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_METHOD → fun_random.gui.game_control.fun_random_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — DECLARES_PROPERTY → fun_random.gui.game_control.fun_random_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.game_control.fun_random_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:31Z | runtime_introspection | Read-only REPL inventory: 246 symbols and 249 relationships.
