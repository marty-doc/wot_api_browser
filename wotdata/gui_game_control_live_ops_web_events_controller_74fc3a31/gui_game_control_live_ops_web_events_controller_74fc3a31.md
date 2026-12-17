# gui.game_control.live_ops_web_events_controller runtime API

- Module: gui.game_control.live_ops_web_events_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:36Z
- Symbols: 163
- Resources: 0

## Runtime symbols

### gui.game_control.live_ops_web_events_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "Configs", 
    "Enum", 
    "Event", 
    "EventManager", 
    "EventState", 
    "ILiveOpsWebEventsController", 
    "ILobbyContext", 
    "LIVE_OPS_WEB_EVENTS_COUNTERS", 
    "LIVE_OPS_WEB_EVENTS_UI_FLAGS", 
    "LiveOpsWebEventsController", 
    "Notifiable", 
    "QUESTS_ALIASES", 
    "SimpleNotifier", 
    "_LOW_QUALITY_PRESETS", 
    "absolute_import", 
    "caches", 
    "dependency", 
    "time_utils"
  ]
}

### gui.game_control.live_ops_web_events_controller.AccountSettings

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

### gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings", 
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

### gui.game_control.live_ops_web_events_controller.Configs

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

### gui.game_control.live_ops_web_events_controller.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.live_ops_web_events_controller.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.Event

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

### gui.game_control.live_ops_web_events_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Event", 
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

### gui.game_control.live_ops_web_events_controller.EventManager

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

### gui.game_control.live_ops_web_events_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.EventManager", 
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

### gui.game_control.live_ops_web_events_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.EventManager"
}

### gui.game_control.live_ops_web_events_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.EventManager", 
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

### gui.game_control.live_ops_web_events_controller.EventState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EVENT_ACTIVE", 
    "POST_EVENT", 
    "PRE_EVENT", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.canShowEventsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventUniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.getEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.getIsFirstEventEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isEntryPointSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isHighQualityPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.markEventEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.markEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.postEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.preEventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.previousEventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.ILobbyContext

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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

### gui.game_control.live_ops_web_events_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

### gui.game_control.live_ops_web_events_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext", 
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

### gui.game_control.live_ops_web_events_controller.LIVE_OPS_WEB_EVENTS_COUNTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.live_ops_web_events_controller.LIVE_OPS_WEB_EVENTS_UI_FLAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_LiveOpsWebEventsController__clear", 
    "_LiveOpsWebEventsController__getEventState", 
    "_LiveOpsWebEventsController__getTimeNow", 
    "_LiveOpsWebEventsController__getTimerDelta", 
    "_LiveOpsWebEventsController__lobbyContext", 
    "_LiveOpsWebEventsController__onServerSettingsChange", 
    "_LiveOpsWebEventsController__resetTimer", 
    "_LiveOpsWebEventsController__timerUpdate", 
    "_LiveOpsWebEventsController__updateSavedTab", 
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "fini", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "init", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "skeletons.gui.game_control.ILiveOpsWebEventsController"
  ]
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getEventState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getTimeNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getTimerDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__updateSavedTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.canShowEventsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.canShowHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventUniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.getEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.getIsFirstEventEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isEntryPointSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isHighQualityPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.markEventEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.markEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/live_ops_web_events_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.postEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.preEventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.previousEventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

### gui.game_control.live_ops_web_events_controller.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.live_ops_web_events_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.live_ops_web_events_controller.QUESTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.live_ops_web_events_controller.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.game_control.live_ops_web_events_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.live_ops_web_events_controller.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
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

- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.Enum — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.EventManager — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.EventManager — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.EventManager — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.EventState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.Event — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.Event.clear (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__clear (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getEventState (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getTimeNow (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getTimerDelta (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__onServerSettingsChange (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__resetTimer (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__timerUpdate (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__updateSavedTab (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.fini (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.init (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onDisconnected (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onLobbyInited (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — DECLARES_PROPERTY → gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController — INHERITS → skeletons.gui.game_control.ILiveOpsWebEventsController (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.Notifiable — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Notifiable — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Notifiable — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Notifiable — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Notifiable — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.QUESTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.SimpleNotifier — DECLARES_METHOD → gui.game_control.live_ops_web_events_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.live_ops_web_events_controller — IMPORTS → gui.server_events.caches (Runtime module namespace reference)
- gui.game_control.live_ops_web_events_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.live_ops_web_events_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:36Z | runtime_introspection | Read-only REPL inventory: 163 symbols and 165 relationships.
