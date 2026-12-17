# gui.impl.lobby.blueprints.blueprint_screen runtime API

- Module: gui.impl.lobby.blueprints.blueprint_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:02Z
- Symbols: 244
- Resources: 0

## Runtime symbols

### gui.impl.lobby.blueprints.blueprint_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "AccountSettings", 
    "BackportTooltipWindow", 
    "BigWorld", 
    "BlueprintScreen", 
    "BlueprintScreenModel", 
    "BlueprintScreenSchemeItemModel", 
    "BlueprintScreenTooltips", 
    "BlueprintTypes", 
    "BlueprintValuePrice", 
    "DISCOUNT_TYPE", 
    "FragmentsBalanceContent", 
    "IConnectionManager", 
    "IItemsCache", 
    "R", 
    "SPECIAL_BLUEPRINT_LEVEL", 
    "STORAGE_BLUEPRINTS_CAROUSEL_FILTER", 
    "TOOLTIPS_CONSTANTS", 
    "UnlockItemActionWithResult", 
    "VEHICLES_WITH_BLUEPRINT_CONFIRM", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "adisp_process", 
    "createTooltipData", 
    "dependency", 
    "dialogs", 
    "event_dispatcher", 
    "factory", 
    "g_blueprintGenerator", 
    "g_clientUpdateManager", 
    "g_techTreeDP", 
    "getBlueprintTooltipData", 
    "getLobbyStateMachine", 
    "getNationalFragmentCD", 
    "getVehTypeIconName", 
    "int2roman", 
    "nations", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings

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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.AccountSettings", 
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

### gui.impl.lobby.blueprints.blueprint_screen.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_BlueprintScreen__accountSettings", 
    "_BlueprintScreen__addListeners", 
    "_BlueprintScreen__checkIsVehicleAvailable", 
    "_BlueprintScreen__connectionMgr", 
    "_BlueprintScreen__convertedIndexes", 
    "_BlueprintScreen__discount", 
    "_BlueprintScreen__fullXpCost", 
    "_BlueprintScreen__getConvertedIndexes", 
    "_BlueprintScreen__getLayout", 
    "_BlueprintScreen__getTooltipData", 
    "_BlueprintScreen__isConversionAvailable", 
    "_BlueprintScreen__itemsCache", 
    "_BlueprintScreen__onBlueprintsSettingsChanged", 
    "_BlueprintScreen__onCloseAction", 
    "_BlueprintScreen__onGoToAllConversion", 
    "_BlueprintScreen__onGoToConversionScreen", 
    "_BlueprintScreen__onOpenVehicleViewBtnClicked", 
    "_BlueprintScreen__onResearchVehicle", 
    "_BlueprintScreen__onSubmitUnavailableConfirm", 
    "_BlueprintScreen__onUnlockVehicle", 
    "_BlueprintScreen__onUpdateBlueprints", 
    "_BlueprintScreen__onUpdateXP", 
    "_BlueprintScreen__removeListeners", 
    "_BlueprintScreen__updateConversionData", 
    "_BlueprintScreen__updateLayout", 
    "_BlueprintScreen__updateResearchPrice", 
    "_BlueprintScreen__vehicle", 
    "_BlueprintScreen__xpCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__checkIsVehicleAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getConvertedIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layout"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getTooltipData

- Kind: method
- Signature: (self, ttId, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ttId", 
      "itemCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__isConversionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onBlueprintsSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onCloseAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onGoToAllConversion

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onGoToConversionScreen

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onOpenVehicleViewBtnClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onResearchVehicle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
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

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onSubmitUnavailableConfirm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUnlockVehicle

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUpdateBlueprints

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUpdateXP

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateConversionData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateLayout

- Kind: method
- Signature: (self, model, layout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "layout"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateResearchPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/blueprint_screen.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen"
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "INIT", 
    "UPDATE", 
    "_initialize", 
    "conversionMaxCost", 
    "getBackBtnLabel", 
    "getBlueprintAnimPaused", 
    "getConversionAvailable", 
    "getConversionMaxCostType", 
    "getCost", 
    "getCurrentStateView", 
    "getDiscount", 
    "getDiscountAbs", 
    "getFilledCount", 
    "getIsAvailableForUnlock", 
    "getIsElite", 
    "getIsPurchased", 
    "getIsSchemeFullCompleted", 
    "getIsUnlocked", 
    "getMaxConvertibleFragmentCount", 
    "getNeedXpToUnlock", 
    "getReceivedCount", 
    "getSchemeCols", 
    "getSchemeItems", 
    "getSchemeRows", 
    "getShowBlueprintInfotypeIcon", 
    "getShowUnavailableConfirm", 
    "getVehicleLevel", 
    "getVehicleName", 
    "getVehicleType", 
    "onClose", 
    "onGoToAllConversion", 
    "onGoToConversionScreen", 
    "onOpenVehicleViewBtnClicked", 
    "onResearchVehicle", 
    "onSubmitUnavailableConfirm", 
    "setBackBtnLabel", 
    "setBlueprintAnimPaused", 
    "setConversionAvailable", 
    "setCost", 
    "setCurrentStateView", 
    "setDiscount", 
    "setDiscountAbs", 
    "setFilledCount", 
    "setIsAvailableForUnlock", 
    "setIsElite", 
    "setIsPurchased", 
    "setIsSchemeFullCompleted", 
    "setIsUnlocked", 
    "setMaxConvertibleFragmentCount", 
    "setNeedXpToUnlock", 
    "setReceivedCount", 
    "setSchemeCols", 
    "setSchemeItems", 
    "setSchemeRows", 
    "setShowBlueprintInfotypeIcon", 
    "setShowUnavailableConfirm", 
    "setVehicleLevel", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.conversionMaxCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel"
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getBackBtnLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getBlueprintAnimPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getConversionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getConversionMaxCostType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getCurrentStateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getDiscountAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getFilledCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsAvailableForUnlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsPurchased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsSchemeFullCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getMaxConvertibleFragmentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getNeedXpToUnlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getReceivedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeCols

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeRows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getShowBlueprintInfotypeIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getShowUnavailableConfirm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setBackBtnLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setBlueprintAnimPaused

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setConversionAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setCurrentStateView

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setDiscountAbs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setFilledCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsAvailableForUnlock

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsPurchased

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsSchemeFullCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsUnlocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setMaxConvertibleFragmentCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setNeedXpToUnlock

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setReceivedCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeCols

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeRows

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setShowBlueprintInfotypeIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setShowUnavailableConfirm

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsNew", 
    "getReceived", 
    "setIsNew", 
    "setReceived"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_scheme_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_scheme_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.getReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_scheme_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_scheme_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.setReceived

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_scheme_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TOOLTIP_BLUEPRINT", 
    "TOOLTIP_BLUEPRINT_CONVERT_COUNT", 
    "TOOLTIP_BLUEPRINT_ITEM_PLACE", 
    "TOOLTIP_XP_DISCOUNT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_tooltips.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getHasDelimeter", 
    "getIcon", 
    "getItemCD", 
    "getNotEnough", 
    "getTooltipId", 
    "getType", 
    "getValue", 
    "setHasDelimeter", 
    "setIcon", 
    "setItemCD", 
    "setNotEnough", 
    "setTooltipId", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getHasDelimeter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getItemCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getNotEnough

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setHasDelimeter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setItemCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setNotEnough

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_value_price.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.DISCOUNT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "MULTIPLIER", 
    "PERCENT", 
    "TRADE_IN_PERCENT", 
    "XP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FragmentsBalanceContent__getFragmentCount", 
    "_FragmentsBalanceContent__getTooltipData", 
    "_FragmentsBalanceContent__itemsCache", 
    "_FragmentsBalanceContent__onUpdateBlueprints", 
    "_FragmentsBalanceContent__updateModel", 
    "_FragmentsBalanceContent__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__getFragmentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__getTooltipData

- Kind: method
- Signature: (self, ttId, fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ttId", 
      "fragmentCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__onUpdateBlueprints

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/fragments_balance_content.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager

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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache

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

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache"
}

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache"
}

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache", 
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

### gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.IItemsCache"
}

### gui.impl.lobby.blueprints.blueprint_screen.STORAGE_BLUEPRINTS_CAROUSEL_FILTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.blueprints.blueprint_screen.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_UnlockItemActionWithResult__unlockAsyncItem", 
    "doAsyncAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions._UnlockItem"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult._UnlockItemActionWithResult__unlockAsyncItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult", 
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

### gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult.doAsyncAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult", 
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

### gui.impl.lobby.blueprints.blueprint_screen.VEHICLES_WITH_BLUEPRINT_CONFIRM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.blueprints.blueprint_screen.ViewSettings"
}

### gui.impl.lobby.blueprints.blueprint_screen.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.blueprints.blueprint_screen.adisp_process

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

### gui.impl.lobby.blueprints.blueprint_screen.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.g_blueprintGenerator

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_BlueprintGenerator__pendingCompound", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_BlueprintGenerator__cachedCompound", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BlueprintGenerator__layouts", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BlueprintGenerator__inProgress", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "helpers.blueprint_generator.BlueprintGenerator"
}

### gui.impl.lobby.blueprints.blueprint_screen.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.impl.lobby.blueprints.blueprint_screen.getBlueprintTooltipData

- Kind: function
- Signature: (ttId, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ttId", 
      "itemCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/blueprints/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.getNationalFragmentCD

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.getVehTypeIconName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vType", 
      "isElite"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.blueprints.blueprint_screen.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getBackBtnLabel (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getBlueprintAnimPaused (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getConversionAvailable (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getConversionMaxCostType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getCost (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getCurrentStateView (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getDiscount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getDiscountAbs (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getFilledCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsAvailableForUnlock (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsPurchased (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsSchemeFullCompleted (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getMaxConvertibleFragmentCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getNeedXpToUnlock (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getReceivedCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeCols (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeItems (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getSchemeRows (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getShowBlueprintInfotypeIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getShowUnavailableConfirm (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setBackBtnLabel (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setBlueprintAnimPaused (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setConversionAvailable (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setCost (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setCurrentStateView (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setDiscount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setDiscountAbs (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setFilledCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsAvailableForUnlock (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsPurchased (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsSchemeFullCompleted (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setMaxConvertibleFragmentCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setNeedXpToUnlock (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setReceivedCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeCols (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeItems (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setSchemeRows (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setShowBlueprintInfotypeIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setShowUnavailableConfirm (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel.conversionMaxCost (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.getReceived (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel.setReceived (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenSchemeItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreenTooltips — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__addListeners (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__checkIsVehicleAvailable (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getConvertedIndexes (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getLayout (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__isConversionAvailable (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onBlueprintsSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onCloseAction (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onGoToAllConversion (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onGoToConversionScreen (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onOpenVehicleViewBtnClicked (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onResearchVehicle (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onSubmitUnavailableConfirm (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUnlockVehicle (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUpdateBlueprints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__onUpdateXP (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__removeListeners (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateConversionData (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateLayout (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._BlueprintScreen__updateResearchPrice (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._finalize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen.createToolTip (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen.viewModel (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintScreen — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getHasDelimeter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getItemCD (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getNotEnough (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.getValue (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setHasDelimeter (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setIcon (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setItemCD (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setNotEnough (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice.setValue (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.BlueprintValuePrice — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.DISCOUNT_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__getFragmentCount (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__onUpdateBlueprints (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._FragmentsBalanceContent__updateModel (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._finalize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent._initialize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.FragmentsBalanceContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.disconnect (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isConnected (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.areaID (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.databaseID (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.loginName (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager.url (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult._UnlockItemActionWithResult__unlockAsyncItem (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult.doAsyncAction (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.UnlockItemActionWithResult — INHERITS → gui.shared.gui_items.items_actions.actions._UnlockItem (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewFlags — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings — DECLARES_METHOD → gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.blueprints.blueprint_screen.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.blueprints.blueprint_screen.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.blueprints.blueprint_screen — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.impl.lobby.blueprints.blueprint_screen — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.blueprints.blueprint_screen — EXPOSES_RUNTIME_INSTANCE → helpers.blueprint_generator.BlueprintGenerator (Instance found in module global namespace)
- gui.impl.lobby.blueprints.blueprint_screen — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.blueprints.blueprint_screen — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:02Z | runtime_introspection | Read-only REPL inventory: 244 symbols and 240 relationships.
