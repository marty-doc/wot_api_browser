# gui.limited_ui.lui_controller runtime API

- Module: gui.limited_ui.lui_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:24Z
- Symbols: 226
- Resources: 0

## Runtime symbols

### gui.limited_ui.lui_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettings", 
    "CACHE_SYNC_REASON", 
    "CallHandlerReason", 
    "Configs", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventManager", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ISystemMessages", 
    "LimitedUIController", 
    "LuiRuleTypes", 
    "NotificationPriorityLevel", 
    "R", 
    "RulesStorageMaker", 
    "SCH_CLIENT_MSG_TYPE", 
    "_ACC_SETTINGS_SWITCHER_FLAG", 
    "_LimitedUIConditionsService", 
    "_SM_TYPE", 
    "_TUTORIAL_HINTS_CLASS_CONDITION", 
    "_logger", 
    "backport", 
    "defaultdict", 
    "dependency", 
    "enum", 
    "events", 
    "g_eventBus", 
    "getTokensInfo", 
    "isOutOfWallet", 
    "itervalues", 
    "logging", 
    "typing"
  ]
}

### gui.limited_ui.lui_controller.AccountSettings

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

### gui.limited_ui.lui_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings", 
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

### gui.limited_ui.lui_controller.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_controller.CallHandlerReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMPLETE_CONDITION", 
    "COMPLETE_RULE", 
    "FEATURE_STATE_CHANGED", 
    "SETTINGS_CHANGED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.limited_ui.lui_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.limited_ui.lui_controller.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.limited_ui.lui_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.EventManager"
}

### gui.limited_ui.lui_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.IItemsCache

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

### gui.limited_ui.lui_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache"
}

### gui.limited_ui.lui_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache", 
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

### gui.limited_ui.lui_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache", 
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

### gui.limited_ui.lui_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache"
}

### gui.limited_ui.lui_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache", 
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

### gui.limited_ui.lui_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache", 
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

### gui.limited_ui.lui_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache"
}

### gui.limited_ui.lui_controller.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.limited_ui.lui_controller.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

### gui.limited_ui.lui_controller.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

### gui.limited_ui.lui_controller.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

### gui.limited_ui.lui_controller.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

### gui.limited_ui.lui_controller.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

### gui.limited_ui.lui_controller.ILobbyContext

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

### gui.limited_ui.lui_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

### gui.limited_ui.lui_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

### gui.limited_ui.lui_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext", 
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

### gui.limited_ui.lui_controller.ISettingsCore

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

### gui.limited_ui.lui_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

### gui.limited_ui.lui_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

### gui.limited_ui.lui_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

### gui.limited_ui.lui_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

### gui.limited_ui.lui_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

### gui.limited_ui.lui_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore", 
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

### gui.limited_ui.lui_controller.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISystemMessages"
}

### gui.limited_ui.lui_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.limited_ui.lui_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_LimitedUIController__buildRules", 
    "_LimitedUIController__changeSwitcherNotifier", 
    "_LimitedUIController__checkCondition", 
    "_LimitedUIController__checkNoviceRulesCompletion", 
    "_LimitedUIController__checkRule", 
    "_LimitedUIController__clear", 
    "_LimitedUIController__clearObservers", 
    "_LimitedUIController__completeRule", 
    "_LimitedUIController__completeRules", 
    "_LimitedUIController__initialize", 
    "_LimitedUIController__isNoviceRulesTurnedOff", 
    "_LimitedUIController__isRuleCompleted", 
    "_LimitedUIController__isRulesForNoviceCompleted", 
    "_LimitedUIController__itemsCache", 
    "_LimitedUIController__lobbyContext", 
    "_LimitedUIController__notifyObservers", 
    "_LimitedUIController__onConditionUpdated", 
    "_LimitedUIController__onItemsCacheSyncCompleted", 
    "_LimitedUIController__onServerSettingsChanged", 
    "_LimitedUIController__onServerSettingsSyncCompleted", 
    "_LimitedUIController__onUpdateLimitedUISettings", 
    "_LimitedUIController__restoreSkippedObservers", 
    "_LimitedUIController__sendSysMessage", 
    "_LimitedUIController__settingsCore", 
    "_LimitedUIController__storeSkippedObservers", 
    "_LimitedUIController__subscribe", 
    "_LimitedUIController__systemMessages", 
    "_LimitedUIController__tryNotifyStateChanged", 
    "_LimitedUIController__turnOffNoviceRules", 
    "_LimitedUIController__unsubscribe", 
    "_LimitedUIController__updateActiveRules", 
    "_LimitedUIController__updateConfig", 
    "_LimitedUIController__updateObservers", 
    "_LimitedUIController__updateStatus", 
    "_LimitedUIController__updateTutorialHints", 
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "fini", 
    "hasConfig", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.ILimitedUIController"
  ]
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__buildRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__changeSwitcherNotifier

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOn"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkCondition

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkNoviceRulesCompletion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__clearObservers

- Kind: method
- Signature: (observers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "observers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__completeRules

- Kind: method
- Signature: (self, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isNoviceRulesTurnedOff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isRulesForNoviceCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__notifyObservers

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onConditionUpdated

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onItemsCacheSyncCompleted

- Kind: method
- Signature: (self, updateReason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onServerSettingsSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onUpdateLimitedUISettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__restoreSkippedObservers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__sendSysMessage

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__storeSkippedObservers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__tryNotifyStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__turnOffNoviceRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateActiveRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateObservers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateTutorialHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "targetID", 
      "arguments"
    ], 
    "code_flags": 67, 
    "defaults": [
      "LimitedUIHintChecker", 
      ""
    ], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

### gui.limited_ui.lui_controller.LimitedUIController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.hasConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

### gui.limited_ui.lui_controller.LimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

### gui.limited_ui.lui_controller.LimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

### gui.limited_ui.lui_controller.LimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

### gui.limited_ui.lui_controller.LimitedUIController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.LimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

### gui.limited_ui.lui_controller.LuiRuleTypes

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

### gui.limited_ui.lui_controller.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_controller.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.RulesStorageMaker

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

### gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRuleData

- Kind: method
- Signature: (idGen, expressionStr, message, ruleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker", 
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

### gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRules

- Kind: method
- Signature: (cls, rawRulesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker", 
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

### gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRulesData

- Kind: method
- Signature: (cls, ruleType, rules, idGen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker", 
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

### gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__normalizeRuleItem

- Kind: method
- Signature: (cls, data, rulesIDs, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker", 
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

### gui.limited_ui.lui_controller.RulesStorageMaker.makeStorage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker", 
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

### gui.limited_ui.lui_controller.RulesStorageMaker.updateStorage

- Kind: method
- Signature: (cls, storage, rawRulesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker", 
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

### gui.limited_ui.lui_controller.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_controller._ACC_SETTINGS_SWITCHER_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.limited_ui.lui_controller._LimitedUIConditionsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LimitedUIConditionsService__onUpdated", 
    "_LimitedUIConditionsService__registerConditions", 
    "_LimitedUIConditionsService__unregisterConditions", 
    "destroy", 
    "fillContext", 
    "updateActiveTokens"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__onUpdated

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__registerConditions

- Kind: method
- Signature: (self, refConditionsInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "refConditionsInfos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__unregisterConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller._LimitedUIConditionsService.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller._LimitedUIConditionsService.fillContext

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller._LimitedUIConditionsService.updateActiveTokens

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller._TUTORIAL_HINTS_CLASS_CONDITION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.limited_ui.lui_controller._logger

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

### gui.limited_ui.lui_controller.defaultdict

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

### gui.limited_ui.lui_controller.getTokensInfo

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
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.isOutOfWallet

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_controller.itervalues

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
    "first_line": 328, 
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

- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.convert (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — DECLARES_METHOD → gui.limited_ui.lui_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.CallHandlerReason — INHERITS → enum.Enum (Runtime class __bases__)
- gui.limited_ui.lui_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.limited_ui.lui_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.EventManager — DECLARES_METHOD → gui.limited_ui.lui_controller.EventManager.clear (Runtime class dictionary)
- gui.limited_ui.lui_controller.EventManager — DECLARES_METHOD → gui.limited_ui.lui_controller.EventManager.register (Runtime class dictionary)
- gui.limited_ui.lui_controller.EventManager — DECLARES_PROPERTY → gui.limited_ui.lui_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.limited_ui.lui_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.Event — DECLARES_METHOD → gui.limited_ui.lui_controller.Event.clear (Runtime class dictionary)
- gui.limited_ui.lui_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.limited_ui.lui_controller.IItemsCache — DECLARES_METHOD → gui.limited_ui.lui_controller.IItemsCache.fini (Runtime class dictionary)
- gui.limited_ui.lui_controller.IItemsCache — DECLARES_METHOD → gui.limited_ui.lui_controller.IItemsCache.init (Runtime class dictionary)
- gui.limited_ui.lui_controller.IItemsCache — DECLARES_METHOD → gui.limited_ui.lui_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.limited_ui.lui_controller.IItemsCache — DECLARES_METHOD → gui.limited_ui.lui_controller.IItemsCache.update (Runtime class dictionary)
- gui.limited_ui.lui_controller.IItemsCache — DECLARES_PROPERTY → gui.limited_ui.lui_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.limited_ui.lui_controller.IItemsCache — DECLARES_PROPERTY → gui.limited_ui.lui_controller.IItemsCache.items (Runtime property descriptor)
- gui.limited_ui.lui_controller.IItemsCache — DECLARES_PROPERTY → gui.limited_ui.lui_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.limited_ui.lui_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ILimitedUIController.isInited (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ILimitedUIController.version (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.update (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_METHOD → gui.limited_ui.lui_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILobbyContext — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.init (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_METHOD → gui.limited_ui.lui_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ISettingsCore.options (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISettingsCore — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.ISystemMessages — DECLARES_METHOD → gui.limited_ui.lui_controller.ISystemMessages.destroy (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISystemMessages — DECLARES_METHOD → gui.limited_ui.lui_controller.ISystemMessages.init (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISystemMessages — DECLARES_METHOD → gui.limited_ui.lui_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISystemMessages — DECLARES_METHOD → gui.limited_ui.lui_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISystemMessages — DECLARES_PROPERTY → gui.limited_ui.lui_controller.ISystemMessages.proto (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__buildRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__changeSwitcherNotifier (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkCondition (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkNoviceRulesCompletion (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkRule (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__clear (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__clearObservers (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__completeRule (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__completeRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__initialize (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isNoviceRulesTurnedOff (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isRulesForNoviceCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__notifyObservers (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onConditionUpdated (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onServerSettingsChanged (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onServerSettingsSyncCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onUpdateLimitedUISettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__restoreSkippedObservers (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__sendSysMessage (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__storeSkippedObservers (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__subscribe (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__tryNotifyStateChanged (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__turnOffNoviceRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__unsubscribe (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateActiveRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateConfig (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateObservers (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateStatus (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateTutorialHints (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.completeAllRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.completeRule (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.fini (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.onAccountBecomePlayer (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.onDisconnected (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.startObserve (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.startObserves (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.stopObserve (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_controller.LimitedUIController.stopObserves (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.LimitedUIController.configVersion (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.LimitedUIController.hasConfig (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.LimitedUIController.isEnabled (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.LimitedUIController.isInited (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.LimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_controller.LimitedUIController.version (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController — INHERITS → skeletons.gui.game_control.ILimitedUIController (Runtime class __bases__)
- gui.limited_ui.lui_controller.LuiRuleTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.limited_ui.lui_controller.NotificationPriorityLevel — DECLARES_METHOD → gui.limited_ui.lui_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.limited_ui.lui_controller.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRuleData (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRulesData (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__normalizeRuleItem (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_controller.RulesStorageMaker.makeStorage (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker — DECLARES_METHOD → gui.limited_ui.lui_controller.RulesStorageMaker.updateStorage (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller._LimitedUIConditionsService — DECLARES_METHOD → gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__onUpdated (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService — DECLARES_METHOD → gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__registerConditions (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService — DECLARES_METHOD → gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__unregisterConditions (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService — DECLARES_METHOD → gui.limited_ui.lui_controller._LimitedUIConditionsService.destroy (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService — DECLARES_METHOD → gui.limited_ui.lui_controller._LimitedUIConditionsService.fillContext (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService — DECLARES_METHOD → gui.limited_ui.lui_controller._LimitedUIConditionsService.updateActiveTokens (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.limited_ui.lui_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.limited_ui.lui_controller — IMPORTS → enum (Runtime module namespace reference)
- gui.limited_ui.lui_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.limited_ui.lui_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.limited_ui.lui_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.limited_ui.lui_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.limited_ui.lui_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:24Z | runtime_introspection | Read-only REPL inventory: 226 symbols and 226 relationships.
