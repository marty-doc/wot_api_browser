# gui.game_control.manual_controller runtime API

- Module: gui.game_control.manual_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:38Z
- Symbols: 171
- Resources: 0

## Runtime symbols

### gui.game_control.manual_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountSettings", 
    "EVENT_BUS_SCOPE", 
    "ILobbyContext", 
    "IManualController", 
    "LOBBY_MENU_MANUAL_TRIGGER_SHOWN", 
    "LobbyStateMachine", 
    "ManualChapterState", 
    "ManualController", 
    "ManualPageTypes", 
    "ManualState", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "logging", 
    "manual_xml_data_reader", 
    "sf_lobby"
  ]
}

### gui.game_control.manual_controller.AccountSettings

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

### gui.game_control.manual_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.AccountSettings", 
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

### gui.game_control.manual_controller.EVENT_BUS_SCOPE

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

### gui.game_control.manual_controller.ILobbyContext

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

### gui.game_control.manual_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

### gui.game_control.manual_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

### gui.game_control.manual_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext", 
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

### gui.game_control.manual_controller.IManualController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "getNewContentCount", 
    "getView", 
    "isActivated", 
    "pageFilter", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.manual_controller.IManualController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.IManualController.getNewContentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.IManualController.getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.IManualController.isActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.IManualController.pageFilter

- Kind: method
- Signature: (self, pageType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.IManualController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pageType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.IManualController.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.IManualController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lessonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LOBBY_MENU_MANUAL_TRIGGER_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.manual_controller.LobbyStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_LobbyStateMachine__findPreviousVisibleState", 
    "_LobbyStateMachine__findRelevantTransition", 
    "_LobbyStateMachine__getBackNavigationTargetAndParams", 
    "_LobbyStateMachine__sortNavigationQueue", 
    "_LobbyStateMachine__updateVisibleRoute", 
    "_Node__counter", 
    "_getListeners", 
    "_process", 
    "addHistoryRemovableStateSelector", 
    "addNavigationTransitionFromParent", 
    "addState", 
    "addStateConfigurator", 
    "addTransitionConfigurator", 
    "backNavigationDescription", 
    "configure", 
    "findOwningSubtree", 
    "getEmptyStateInSubtreeOf", 
    "getNonEmptyEnteredStates", 
    "getRelatedView", 
    "getStateByCls", 
    "getStateByID", 
    "getStateByViewKey", 
    "getStateFromView", 
    "getUntrackedStateFor", 
    "post", 
    "removeSubtreePrefix", 
    "start", 
    "stop", 
    "visibleRouteInfo", 
    "visibleState"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transitions"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentVisibleState", 
      "peekOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.addHistoryRemovableStateSelector

- Kind: method
- Signature: (self, selector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.addNavigationTransitionFromParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "TransitionType.INTERNAL", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.addStateConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.addTransitionConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.backNavigationDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

### gui.game_control.manual_controller.LobbyStateMachine.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.findOwningSubtree

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.getEmptyStateInSubtreeOf

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.getNonEmptyEnteredStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "predicate", 
      "onlyLeaves", 
      "withNavigationDescription"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.getRelatedView

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.getStateByCls

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.getStateByViewKey

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81951, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.getStateFromView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.getUntrackedStateFor

- Kind: method
- Signature: (self, scope, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scope", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.removeSubtreePrefix

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doValidate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.LobbyStateMachine.visibleRouteInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

### gui.game_control.manual_controller.LobbyStateMachine.visibleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

### gui.game_control.manual_controller.ManualChapterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "goTo", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.game_control.manual_controller.ManualChapterState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualChapterState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualChapterState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualChapterState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualChapterState.goTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "chapterIndex", 
      "pageIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualChapterState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualChapterState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_ManualController__countNewContent", 
    "_ManualController__getChapters", 
    "_ManualController__initChaptersSettings", 
    "_ManualController__onAccountBecomePlayer", 
    "_ManualController__onChapterClosed", 
    "app", 
    "clear", 
    "collectUnreadPages", 
    "fini", 
    "getChapterUIData", 
    "getChapterView", 
    "getChaptersUIData", 
    "getDescrLabelBackBtn", 
    "getNewContentCount", 
    "getView", 
    "init", 
    "isActivated", 
    "isChapterViewOnScreen", 
    "lobbyContext", 
    "pageFilter", 
    "show", 
    "showChapterView"
  ], 
  "bases": [
    "skeletons.gui.game_control.IManualController"
  ]
}

### gui.game_control.manual_controller.ManualController._ManualController__countNewContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController._ManualController__getChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController._ManualController__initChaptersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController._ManualController__onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController._ManualController__onChapterClosed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

### gui.game_control.manual_controller.ManualController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.collectUnreadPages

- Kind: method
- Signature: (self, chapters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.getChapterUIData

- Kind: method
- Signature: (self, chapterIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.getChapterView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.getChaptersUIData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.getDescrLabelBackBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.getNewContentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.isActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.isChapterViewOnScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.pageFilter

- Kind: method
- Signature: (self, pageType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pageType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lessonID", 
      "descrLabelBackBtn"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualController.showChapterView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterIndex", 
      "pageIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/game_control/manual_controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualPageTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HINTS_PAGE", 
    "MAPS_TRAINING_PAGE", 
    "VIDEO_PAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.manual_controller.ManualState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "compareParams", 
    "getNavigationDescription", 
    "goTo", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.game_control.manual_controller.ManualState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "params", 
      "otherParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualState.goTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "chapterIndex", 
      "pageIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller.ManualState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.manual_controller.ManualState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/states.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.manual_controller._logger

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

### gui.game_control.manual_controller.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.game_control.manual_controller.getLobbyStateMachine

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

### gui.game_control.manual_controller.sf_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — DECLARES_METHOD → gui.game_control.manual_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.manual_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.manual_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.manual_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.manual_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.manual_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.manual_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.manual_controller.IManualController — DECLARES_METHOD → gui.game_control.manual_controller.IManualController.clear (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController — DECLARES_METHOD → gui.game_control.manual_controller.IManualController.getNewContentCount (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController — DECLARES_METHOD → gui.game_control.manual_controller.IManualController.getView (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController — DECLARES_METHOD → gui.game_control.manual_controller.IManualController.isActivated (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController — DECLARES_METHOD → gui.game_control.manual_controller.IManualController.pageFilter (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController — DECLARES_METHOD → gui.game_control.manual_controller.IManualController.show (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine._getListeners (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine._process (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.addState (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.configure (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.getStateByID (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.post (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.start (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_METHOD → gui.game_control.manual_controller.LobbyStateMachine.stop (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_PROPERTY → gui.game_control.manual_controller.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_PROPERTY → gui.game_control.manual_controller.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- gui.game_control.manual_controller.LobbyStateMachine — DECLARES_PROPERTY → gui.game_control.manual_controller.LobbyStateMachine.visibleState (Runtime property descriptor)
- gui.game_control.manual_controller.LobbyStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.game_control.manual_controller.LobbyStateMachine — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.game_control.manual_controller.ManualChapterState — DECLARES_METHOD → gui.game_control.manual_controller.ManualChapterState._getViewLoadCtx (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState — DECLARES_METHOD → gui.game_control.manual_controller.ManualChapterState._onEntered (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState — DECLARES_METHOD → gui.game_control.manual_controller.ManualChapterState._onExited (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState — DECLARES_METHOD → gui.game_control.manual_controller.ManualChapterState.getNavigationDescription (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState — DECLARES_METHOD → gui.game_control.manual_controller.ManualChapterState.goTo (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState — DECLARES_METHOD → gui.game_control.manual_controller.ManualChapterState.registerTransitions (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState — DECLARES_METHOD → gui.game_control.manual_controller.ManualChapterState.serializeParams (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController._ManualController__countNewContent (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController._ManualController__getChapters (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController._ManualController__initChaptersSettings (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController._ManualController__onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController._ManualController__onChapterClosed (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.clear (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.collectUnreadPages (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.fini (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.getChapterUIData (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.getChapterView (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.getChaptersUIData (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.getDescrLabelBackBtn (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.getNewContentCount (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.getView (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.init (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.isActivated (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.isChapterViewOnScreen (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.pageFilter (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.show (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_METHOD → gui.game_control.manual_controller.ManualController.showChapterView (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController — DECLARES_PROPERTY → gui.game_control.manual_controller.ManualController.app (Runtime property descriptor)
- gui.game_control.manual_controller.ManualController — INHERITS → skeletons.gui.game_control.IManualController (Runtime class __bases__)
- gui.game_control.manual_controller.ManualPageTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.manual_controller.ManualState — DECLARES_METHOD → gui.game_control.manual_controller.ManualState._getViewLoadCtx (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState — DECLARES_METHOD → gui.game_control.manual_controller.ManualState.compareParams (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState — DECLARES_METHOD → gui.game_control.manual_controller.ManualState.getNavigationDescription (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState — DECLARES_METHOD → gui.game_control.manual_controller.ManualState.goTo (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState — DECLARES_METHOD → gui.game_control.manual_controller.ManualState.registerTransitions (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.game_control.manual_controller.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.game_control.manual_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.manual_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.manual_controller — IMPORTS → gui.doc_loaders.manual_xml_data_reader (Runtime module namespace reference)
- gui.game_control.manual_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.manual_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.manual_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:38Z | runtime_introspection | Read-only REPL inventory: 171 symbols and 173 relationships.
