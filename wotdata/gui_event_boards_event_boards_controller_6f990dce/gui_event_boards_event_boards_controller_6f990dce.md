# gui.event_boards.event_boards_controller runtime API

- Module: gui.event_boards.event_boards_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:06Z
- Symbols: 276
- Resources: 0

## Runtime symbols

### gui.event_boards.event_boards_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AccountSettings", 
    "ELEN_NOTIFICATIONS", 
    "EVENT_BOARDS", 
    "EVENT_STATE", 
    "EventBoardsController", 
    "EventBoardsGetEventDataCtx", 
    "EventBoardsGetHangarFlagCtx", 
    "EventBoardsGetLeaderboardCtx", 
    "EventBoardsGetMyEventTopCtx", 
    "EventBoardsGetMyLeaderboardPositionCtx", 
    "EventBoardsGetPlayerDataCtx", 
    "EventBoardsGetPlayerProgressionCtx", 
    "EventBoardsJoinEventCtx", 
    "EventBoardsLeaveEventCtx", 
    "EventBoardsSettings", 
    "HangarFlagData", 
    "IConnectionManager", 
    "IEventBoardController", 
    "IEventBoardsListener", 
    "IGlobalListener", 
    "IItemsCache", 
    "IPlayerProgression", 
    "IWebController", 
    "LeaderBoard", 
    "MISSIONS_CONSTANTS", 
    "MyInfoInLeaderBoard", 
    "Response", 
    "ResponseCodes", 
    "SET_DATA_STATUS_CODE", 
    "SM_TYPE", 
    "SUCCESS_STATUSES", 
    "SystemMessages", 
    "_crdt", 
    "_logger", 
    "_ms", 
    "_psr", 
    "adisp_async", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "logging", 
    "prb_getters", 
    "typing"
  ]
}

### gui.event_boards.event_boards_controller.AccountSettings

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

### gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.AccountSettings", 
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

### gui.event_boards.event_boards_controller.ELEN_NOTIFICATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 271, 
  "attribute_names": [
    "AWARDS_CLASS_AT_SPG", 
    "AWARDS_CLASS_HEAVYTANK", 
    "AWARDS_CLASS_LIGHTTANK", 
    "AWARDS_CLASS_MEDIUMTANK", 
    "AWARDS_CLASS_SPG", 
    "AWARDS_LEVEL", 
    "AWARDS_NATION_CHINA", 
    "AWARDS_NATION_CZECH", 
    "AWARDS_NATION_FRANCE", 
    "AWARDS_NATION_GERMANY", 
    "AWARDS_NATION_JAPAN", 
    "AWARDS_NATION_POLAND", 
    "AWARDS_NATION_SWEDEN", 
    "AWARDS_NATION_UK", 
    "AWARDS_NATION_USA", 
    "AWARDS_NATION_USSR", 
    "AWARDS_TOOLTIP_CLASS", 
    "AWARDS_TOOLTIP_LEVEL", 
    "AWARDS_TOOLTIP_NATION", 
    "AWARDS_VEHICLE", 
    "BADGESGROUP_TOOLTIP_HEADER", 
    "BADGE_TOOLTIP_DESCRIPTION", 
    "BLOCK_AWARD", 
    "BLOCK_OBJECTIVE", 
    "BLOCK_TASK", 
    "BUTTON_AWARDS", 
    "BUTTON_AWARDS_TOOLTIP", 
    "BUTTON_REGULATIONS", 
    "BUTTON_REGULATIONS_TOOLTIP", 
    "CONDITION_BATTLETYPE_RANDOM", 
    "CONDITION_BATTLETYPE_RANKED", 
    "CONDITION_BATTLETYPE_SQUADALLOWED", 
    "CONDITION_BATTLETYPE_SQUADNOTALLOWED", 
    "CONDITION_PRIMETIME_ANY", 
    "CONDITION_PRIMETIME_CHOSEN", 
    "CONDITION_VEHICLE_CHOSEN", 
    "CONDITION_VEHICLE_EXIST", 
    "CONDITION_VEHICLE_MISSING", 
    "CONDITION_VEHICLE_SINGLE", 
    "EXCEL_AWARD_TITLE", 
    "EXCEL_BTNCLOSE", 
    "EXCEL_GROUP_TITLE", 
    "EXCEL_HEADER_REASON_BATTLESLEFT", 
    "EXCEL_NODATA", 
    "EXCEL_PARTICIPATE_JOIN", 
    "EXCEL_PARTICIPATE_NOTPARTICIPATED", 
    "EXCEL_SUBHEADER", 
    "HEADER_PARTICIPATE_BUTTON_JOIN", 
    "HEADER_PARTICIPATE_BUTTON_LEAVE", 
    "HEADER_PARTICIPATE_FINISHED", 
    "HEADER_PARTICIPATE_NOTSTARTED", 
    "HEADER_PARTICIPATE_REASON_BYAGE", 
    "HEADER_PARTICIPATE_REASON_CANTJOIN", 
    "HEADER_PARTICIPATE_REASON_LEFTEVENT", 
    "HEADER_PARTICIPATE_STARTED", 
    "HEADER_TIMER", 
    "MAINTENANCE_BODY", 
    "MAINTENANCE_TITLE", 
    "MAINTENANCE_UPDATE", 
    "NOTIFICATION_BUTTONS_DETAILS", 
    "NOTIFICATION_EVENTFINISHED_BODY", 
    "NOTIFICATION_EVENTFINISHED_HEADER", 
    "NOTIFICATION_EVENTJOIN_AFTERSTART_BODY", 
    "NOTIFICATION_EVENTJOIN_AFTERSTART_HEADER", 
    "NOTIFICATION_EVENTJOIN_BEFORESTART_BODY", 
    "NOTIFICATION_EVENTJOIN_BEFORESTART_HEADER", 
    "NOTIFICATION_EVENTJOIN_CONDITIONSFAILED_BODY", 
    "NOTIFICATION_EVENTJOIN_REGISTRATIONDEADLINE_BODY", 
    "NOTIFICATION_EVENTLEAVE_AFTERSTART_BODY", 
    "NOTIFICATION_EVENTLEAVE_AFTERSTART_HEADER", 
    "NOTIFICATION_EVENTLEAVE_BEFORESTART_BODY", 
    "NOTIFICATION_EVENTLEAVE_BEFORESTART_HEADER", 
    "NOTIFICATION_EVENTLEAVE_REGISTRATIONDEADLINE_BODY", 
    "NOTIFICATION_EVENTSTARTED_BODY", 
    "NOTIFICATION_EVENTSTARTED_HEADER", 
    "NOTIFICATION_UNKNOWNERROR_BODY", 
    "ORDERS_TITLE", 
    "POPOVER_BUTTONS_CANCEL", 
    "POPOVER_BUTTONS_RATING", 
    "POPOVER_BUTTONS_SELECT", 
    "POPOVER_NOVEHICLES", 
    "POPOVER_RESETFILTER", 
    "POPOVER_TITLE", 
    "POPOVER_TITLE_VEHICLE", 
    "POPOVER_TOOLTIP_CLASS", 
    "POPOVER_TOOLTIP_LEVEL", 
    "POPOVER_TOOLTIP_NATION", 
    "SERVER_LIST", 
    "SERVER_NOSUITABLE_BODY", 
    "SERVER_NOSUITABLE_HEADER", 
    "SERVER_NOSUITABLE_SERVER", 
    "STATUS_BESTRESULTS_MANY", 
    "STATUS_BESTRESULTS_ONE", 
    "STATUS_CANTJOIN_NOTAVAILABLE", 
    "STATUS_CANTJOIN_REASON_BANNED", 
    "STATUS_CANTJOIN_REASON_BYAGE", 
    "STATUS_CANTJOIN_REASON_BYBATTLESCOUNT", 
    "STATUS_CANTJOIN_REASON_BYWINRATEHIGH", 
    "STATUS_CANTJOIN_REASON_BYWINRATELOW", 
    "STATUS_CANTJOIN_REASON_ENDREGISTRATION", 
    "STATUS_CANTJOIN_REASON_ENDREGISTRATION_TOOLTIP", 
    "STATUS_CANTJOIN_REASON_LEFTEVENT", 
    "STATUS_CANTJOIN_REASON_LEFTEVENT_TOOLTIP", 
    "STATUS_CANTJOIN_REASON_MANY", 
    "STATUS_CANTJOIN_REASON_MORETHANONE", 
    "STATUS_CANTJOIN_REASON_OUTOFRATING", 
    "STATUS_CANTJOIN_REASON_SPECIAL", 
    "STATUS_CANTJOIN_REASON_VEHICLESMISSING", 
    "STATUS_PARTICIPATE_CANTJOIN", 
    "STATUS_PARTICIPATE_NEEDMOREBATTLES", 
    "STATUS_PARTICIPATE_NOTPARTICIPATED", 
    "SUMMARY_AVERAGEDAMAGE", 
    "SUMMARY_AVERAGEDAMAGEASSISTED", 
    "SUMMARY_AVERAGEXP", 
    "SUMMARY_BATTLES", 
    "SUMMARY_DAMAGE", 
    "SUMMARY_DAMAGEASSIST", 
    "SUMMARY_DAMAGEBLOCKED", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_AWARD", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_GROUP", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_POSITION", 
    "SUMMARY_DESCRIPTION_MAX_CLASS", 
    "SUMMARY_DESCRIPTION_MAX_ENUM", 
    "SUMMARY_DESCRIPTION_MAX_LEVEL", 
    "SUMMARY_DESCRIPTION_MAX_NATION", 
    "SUMMARY_DESCRIPTION_MAX_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_NATION", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMN_ENUM", 
    "SUMMARY_DESCRIPTION_SUMN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMN_NATION", 
    "SUMMARY_DESCRIPTION_SUMN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMSEQN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMSEQN_ENUM", 
    "SUMMARY_DESCRIPTION_SUMSEQN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMSEQN_NATION", 
    "SUMMARY_DESCRIPTION_SUMSEQN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUM_CLASS", 
    "SUMMARY_DESCRIPTION_SUM_ENUM", 
    "SUMMARY_DESCRIPTION_SUM_LEVEL", 
    "SUMMARY_DESCRIPTION_SUM_NATION", 
    "SUMMARY_DESCRIPTION_SUM_VEHICLE", 
    "SUMMARY_DESTROYEDVEHICLES", 
    "SUMMARY_FIGHTINSQUAAD", 
    "SUMMARY_FIGHTNOTINSQUAAD", 
    "SUMMARY_ORIGINALXP", 
    "SUMMARY_PARAM_ALL_ENUM", 
    "SUMMARY_PARAM_MAX_DAMAGEASSISTED", 
    "SUMMARY_PARAM_MAX_DAMAGEDEALT", 
    "SUMMARY_PARAM_MAX_ORIGINALXP", 
    "SUMMARY_PARAM_MAX_XP", 
    "SUMMARY_PARAM_SUMALL_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMALL_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMALL_ORIGINALXP", 
    "SUMMARY_PARAM_SUMALL_WINS", 
    "SUMMARY_PARAM_SUMALL_XP", 
    "SUMMARY_PARAM_SUMMSEQN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMMSEQN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMMSEQN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMMSEQN_XP", 
    "SUMMARY_PARAM_SUMN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMN_XP", 
    "SUMMARY_PARAM_SUMSEQN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMSEQN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMSEQN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMSEQN_XP", 
    "SUMMARY_POSITION", 
    "SUMMARY_RESULT_DRAW", 
    "SUMMARY_RESULT_ENUM", 
    "SUMMARY_RESULT_LOSS", 
    "SUMMARY_RESULT_WIN", 
    "SUMMARY_STATUS", 
    "SUMMARY_WINRATE", 
    "TABLE_HEADER_PLAYER", 
    "TABLE_HEADER_POSITION", 
    "TABLE_SELECTPARTICIPATEBTN", 
    "TABLE_SELECTRATINGBTN", 
    "TABLE_SELECTREGISTRATIONBTN", 
    "TABLE_STRIPE_ALL_TITLE_ENUM", 
    "TABLE_STRIPE_BRONZE_TITLE", 
    "TABLE_STRIPE_GOLDCUSTOM_TITLE", 
    "TABLE_STRIPE_GOLD_TITLE", 
    "TABLE_STRIPE_IRON_TITLE", 
    "TABLE_STRIPE_SILVER_TITLE", 
    "TABLE_STRIPE_WOOD_TITLE", 
    "TASK_EVENTTYPE_ALL", 
    "TASK_EVENTTYPE_CLASS", 
    "TASK_EVENTTYPE_ENUM", 
    "TASK_EVENTTYPE_LEVEL", 
    "TASK_EVENTTYPE_NATION", 
    "TASK_EVENTTYPE_VEHICLE", 
    "TASK_OBJECTIVE_ALL_ENUM", 
    "TASK_OBJECTIVE_MAX_DAMAGEASSISTED", 
    "TASK_OBJECTIVE_MAX_DAMAGEDEALT", 
    "TASK_OBJECTIVE_MAX_ORIGINALXP", 
    "TASK_OBJECTIVE_MAX_XP", 
    "TASK_OBJECTIVE_SUM_DAMAGEASSISTED", 
    "TASK_OBJECTIVE_SUM_DAMAGEDEALT", 
    "TASK_OBJECTIVE_SUM_ORIGINALXP", 
    "TASK_OBJECTIVE_SUM_WINS", 
    "TASK_OBJECTIVE_SUM_XP", 
    "TASK_OBJPARAM_DAMAGEASSISTED", 
    "TASK_OBJPARAM_DAMAGEDEALT", 
    "TASK_OBJPARAM_ORIGINALXP", 
    "TASK_OBJPARAM_WINS", 
    "TASK_OBJPARAM_XP", 
    "TASK_SELECTION_ENUM", 
    "TASK_SELECTION_MAX", 
    "TASK_SELECTION_SUMALL", 
    "TASK_SELECTION_SUMMSEQN", 
    "TASK_SELECTION_SUMN", 
    "TASK_SELECTION_SUMSEQN", 
    "TIME_DAY_ENUM", 
    "TIME_DAY_TODAY", 
    "TIME_DAY_TOMORROW", 
    "TIME_DAY_YESTERDAY", 
    "TIME_EVENTFINISHED", 
    "TIME_PERIOD_DAY", 
    "TIME_PERIOD_ENUM", 
    "TIME_PERIOD_HOUR", 
    "TIME_PERIOD_MINUTE", 
    "TIME_TIMETO_END", 
    "TIME_TIMETO_ENDREGISTRATION", 
    "TIME_TIMETO_START", 
    "TOOLTIP_AWARDICON", 
    "TOOLTIP_TOP

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_max

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sum

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sumn

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sumseqn

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_param_all

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_result

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.table_stripe_all_title

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.task_eventtype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.task_objective_all

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.time_day

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.time_period

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.tooltip_top_amount

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_BOARDS.tooltip_top_description_all

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EVENT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CANCELED", 
    "JOINED", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_EventBoardsController__checkStartedFinishedEvents", 
    "_EventBoardsController__complexWarningNotification", 
    "_EventBoardsController__getAvailableVehicles", 
    "_EventBoardsController__handleJoinEventNotification", 
    "_EventBoardsController__handleLeaveEventNotification", 
    "_EventBoardsController__handleResponseNotifications", 
    "_EventBoardsController__isSuccessResponse", 
    "_EventBoardsController__standardErrorNotification", 
    "clanController", 
    "cleanEventsData", 
    "connectionMgr", 
    "fini", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "itemsCache", 
    "joinEvent", 
    "leaveEvent", 
    "sendRequest", 
    "updateHangarFlag"
  ], 
  "bases": [
    "skeletons.gui.event_boards_controllers.IEventBoardController", 
    "gui.event_boards.listener.IEventBoardsListener", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__checkStartedFinishedEvents

- Kind: method
- Signature: (self, isTabVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTabVisited"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__complexWarningNotification

- Kind: method
- Signature: (header, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "header", 
      "body"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__getAvailableVehicles

- Kind: method
- Signature: (self, vehicleIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIds"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleJoinEventNotification

- Kind: method
- Signature: (self, response, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "response", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleLeaveEventNotification

- Kind: method
- Signature: (self, response, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "response", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleResponseNotifications

- Kind: method
- Signature: (self, response, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "response", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__isSuccessResponse

- Kind: method
- Signature: (response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__standardErrorNotification

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController.getEvents

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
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

### gui.event_boards.event_boards_controller.EventBoardsController.getEventsSettingsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController.getHangarFlag

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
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

### gui.event_boards.event_boards_controller.EventBoardsController.getHangarFlagData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController.getLeaderboard

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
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

### gui.event_boards.event_boards_controller.EventBoardsController.getMyEventsTopData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController.getMyLeaderboardInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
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

### gui.event_boards.event_boards_controller.EventBoardsController.getPlayerEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController.getPlayerProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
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

### gui.event_boards.event_boards_controller.EventBoardsController.hasEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController.isElenQuestsStatusWrong

- Kind: method
- Signature: (self, currentEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentEvent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsController.joinEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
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

### gui.event_boards.event_boards_controller.EventBoardsController.leaveEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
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

### gui.event_boards.event_boards_controller.EventBoardsController.sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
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

### gui.event_boards.event_boards_controller.EventBoardsController.updateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventBoardsGetLeaderboardCtx__eventID", 
    "_EventBoardsGetLeaderboardCtx__leaderboardID", 
    "_EventBoardsGetLeaderboardCtx__pageNumber", 
    "getEventID", 
    "getLeaderboardID", 
    "getPageNumber", 
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getPageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EventBoardsGetMyEventTopCtx__eventID", 
    "getEventID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EventBoardsGetMyLeaderboardPositionCtx__eventID", 
    "_EventBoardsGetMyLeaderboardPositionCtx__leaderboardID", 
    "getEventID", 
    "getLeaderboardID", 
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EventBoardsGetPlayerProgressionCtx__eventID", 
    "_EventBoardsGetPlayerProgressionCtx__leaderboardID", 
    "getEventID", 
    "getLeaderboardID", 
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EventBoardsJoinEventCtx__eventID", 
    "getEventID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EventBoardsLeaveEventCtx__eventID", 
    "getEventID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "cleanEventsData", 
    "fini", 
    "getEventsSettings", 
    "getMyEventsTop", 
    "getPlayerEventsData", 
    "hasEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_controller.EventBoardsSettings.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsSettings.getEventsSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsSettings.getMyEventsTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsSettings.getPlayerEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.EventBoardsSettings.hasEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.HangarFlagData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_DATA", 
    "EXPECTED_FIELDS_META", 
    "_HangarFlagData__isDataStructureValid", 
    "canJoin", 
    "cleanEventsData", 
    "getHangarFlags", 
    "isRegistered", 
    "isSpecialAccount", 
    "setData", 
    "wasCanceled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_controller.HangarFlagData._HangarFlagData__isDataStructureValid

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.HangarFlagData.canJoin

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.HangarFlagData.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.HangarFlagData.getHangarFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.HangarFlagData.isRegistered

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.HangarFlagData.isSpecialAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.HangarFlagData.setData

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.HangarFlagData.wasCanceled

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.HangarFlagData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IConnectionManager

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

### gui.event_boards.event_boards_controller.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager", 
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

### gui.event_boards.event_boards_controller.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IConnectionManager"
}

### gui.event_boards.event_boards_controller.IEventBoardController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_controller.IEventBoardController.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IEventBoardController.getEvents

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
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

### gui.event_boards.event_boards_controller.IEventBoardController.getEventsSettingsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IEventBoardController.getHangarFlag

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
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

### gui.event_boards.event_boards_controller.IEventBoardController.getHangarFlagData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IEventBoardController.getLeaderboard

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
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

### gui.event_boards.event_boards_controller.IEventBoardController.getMyEventsTopData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IEventBoardController.getMyLeaderboardInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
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

### gui.event_boards.event_boards_controller.IEventBoardController.getPlayerEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IEventBoardController.getPlayerProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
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

### gui.event_boards.event_boards_controller.IEventBoardController.hasEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IEventBoardController.isElenQuestsStatusWrong

- Kind: method
- Signature: (self, currentEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IEventBoardController.joinEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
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

### gui.event_boards.event_boards_controller.IEventBoardController.leaveEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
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

### gui.event_boards.event_boards_controller.IEventBoardController.updateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IEventBoardsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onUpdateHangarFlag"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### gui.event_boards.event_boards_controller.IEventBoardsListener.onUpdateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IEventBoardsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IGlobalListener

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

### gui.event_boards.event_boards_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IGlobalListener", 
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

### gui.event_boards.event_boards_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IGlobalListener", 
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

### gui.event_boards.event_boards_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IGlobalListener", 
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

### gui.event_boards.event_boards_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IGlobalListener", 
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

### gui.event_boards.event_boards_controller.IItemsCache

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

### gui.event_boards.event_boards_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache"
}

### gui.event_boards.event_boards_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache", 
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

### gui.event_boards.event_boards_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache", 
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

### gui.event_boards.event_boards_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache"
}

### gui.event_boards.event_boards_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache", 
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

### gui.event_boards.event_boards_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache", 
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

### gui.event_boards.event_boards_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IItemsCache"
}

### gui.event_boards.event_boards_controller.IPlayerProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isDataStructureValid", 
    "fromRawData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_controller.IPlayerProgression._isDataStructureValid

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IPlayerProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IPlayerProgression.fromRawData

- Kind: method
- Signature: (cls, rawData, eventID, leaderboardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IPlayerProgression", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "rawData", 
      "eventID", 
      "leaderboardID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.event_boards.event_boards_controller.IWebController"
}

### gui.event_boards.event_boards_controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CALCULATION_METHODS_EXPECTED_FIELDS", 
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_DATA", 
    "EXPECTED_FIELDS_META", 
    "EXPECTED_FIELDS_META_REWARDS", 
    "_LeaderBoard__isDataStructureValid", 
    "getExcelItems", 
    "getLastLeaderboardRecalculationTS", 
    "getLeaderboardID", 
    "getLeaderboardType", 
    "getNextLeaderboardRecalculationTS", 
    "getPageNumber", 
    "getPagesAmount", 
    "getRecalculationInterval", 
    "getRewards", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_controller.LeaderBoard._LeaderBoard__isDataStructureValid

- Kind: method
- Signature: (self, rawData, infoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rawData", 
      "infoType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard.getExcelItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard.getLastLeaderboardRecalculationTS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard.getLeaderboardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard.getNextLeaderboardRecalculationTS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard.getPageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard.getPagesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard.getRecalculationInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.LeaderBoard.setData

- Kind: method
- Signature: (self, rawData, leaderboardID, infoType, leaderboardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.LeaderBoard", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "rawData", 
      "leaderboardID", 
      "infoType", 
      "leaderboardType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MISSIONS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ELEN_EVENT_FINISHED_NOTIFICATION", 
    "ELEN_EVENT_STARTED_NOTIFICATION", 
    "ELEN_EVENT_TAB_VISITED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "_MyInfoInLeaderBoard__isDataStructureValid", 
    "getBattlesCount", 
    "getClanColor", 
    "getClanTag", 
    "getEventID", 
    "getIsInsideViewsize", 
    "getLastInLeaderboardValue", 
    "getLeaderboardID", 
    "getP1", 
    "getP2", 
    "getP3", 
    "getPageNumber", 
    "getRank", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard._MyInfoInLeaderBoard__isDataStructureValid

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getClanColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getClanTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getIsInsideViewsize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getLastInLeaderboardValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP1

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getPageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.setData

- Kind: method
- Signature: (self, rawData, eventID, leaderboardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rawData", 
      "eventID", 
      "leaderboardID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.Response

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getCode", 
    "getData", 
    "getExtraCode", 
    "getHeaders", 
    "getTxtString", 
    "isSuccess"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract._Response"
  ]
}

### gui.event_boards.event_boards_controller.Response.getCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.Response.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.Response.getExtraCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.Response.getHeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.Response.getTxtString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.Response.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_controller.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_controller.ResponseCodes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_controller.SET_DATA_STATUS_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ERROR", 
    "OK", 
    "RETURN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.event_boards.event_boards_controller._crdt

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 121, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.event_boards.event_boards_controller._logger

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

### gui.event_boards.event_boards_controller._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.event_boards.event_boards_controller._psr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BYAGE", 
    "BYBAN", 
    "BYBATTLESCOUNT", 
    "BYWINRATE", 
    "SPECIALACCOUNT", 
    "VEHICLESMISSING", 
    "WASUNREGISTERED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.event_boards.event_boards_controller.adisp_async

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

### gui.event_boards.event_boards_controller.adisp_process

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.convert (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.event_boards.event_boards_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_max (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sum (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sumn (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_description_sumseqn (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_param_all (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.summary_result (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.table_stripe_all_title (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.task_eventtype (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.task_objective_all (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.task_selection (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.time_day (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.time_period (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.tooltip_top_amount (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — DECLARES_METHOD → gui.event_boards.event_boards_controller.EVENT_BOARDS.tooltip_top_description_all (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EVENT_BOARDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EVENT_STATE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__checkStartedFinishedEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__complexWarningNotification (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__getAvailableVehicles (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleJoinEventNotification (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleLeaveEventNotification (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__handleResponseNotifications (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__isSuccessResponse (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController._EventBoardsController__standardErrorNotification (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.fini (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.getEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.getEventsSettingsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.getHangarFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.getHangarFlagData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.getLeaderboard (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.getMyEventsTopData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.getPlayerEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.getPlayerProgression (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.hasEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.joinEvent (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.leaveEvent (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.sendRequest (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsController.updateHangarFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsController — INHERITS → gui.event_boards.listener.IEventBoardsListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsController — INHERITS → skeletons.gui.event_boards_controllers.IEventBoardController (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx.getSingulizerKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetEventDataCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetHangarFlagCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getPageNumber (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx.getSingulizerKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetLeaderboardCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyEventTopCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx.getSingulizerKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetMyLeaderboardPositionCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerDataCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx.getSingulizerKey (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsGetPlayerProgressionCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsJoinEventCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx.getRequestType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsLeaveEventCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.event_boards.event_boards_controller.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsSettings.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsSettings.fini (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsSettings.getEventsSettings (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsSettings.getMyEventsTop (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsSettings.getPlayerEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_controller.EventBoardsSettings.hasEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.EventBoardsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_controller.HangarFlagData._HangarFlagData__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_controller.HangarFlagData.canJoin (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_controller.HangarFlagData.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_controller.HangarFlagData.getHangarFlags (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_controller.HangarFlagData.isRegistered (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_controller.HangarFlagData.isSpecialAccount (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_controller.HangarFlagData.setData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_controller.HangarFlagData.wasCanceled (Runtime class dictionary)
- gui.event_boards.event_boards_controller.HangarFlagData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_METHOD → gui.event_boards.event_boards_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IConnectionManager.url (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.getEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IEventBoardsListener — DECLARES_METHOD → gui.event_boards.event_boards_controller.IEventBoardsListener.onUpdateHangarFlag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IEventBoardsListener — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IGlobalListener — DECLARES_METHOD → gui.event_boards.event_boards_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IGlobalListener — DECLARES_METHOD → gui.event_boards.event_boards_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IGlobalListener — DECLARES_METHOD → gui.event_boards.event_boards_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IGlobalListener — DECLARES_METHOD → gui.event_boards.event_boards_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IItemsCache — DECLARES_METHOD → gui.event_boards.event_boards_controller.IItemsCache.fini (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IItemsCache — DECLARES_METHOD → gui.event_boards.event_boards_controller.IItemsCache.init (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IItemsCache — DECLARES_METHOD → gui.event_boards.event_boards_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IItemsCache — DECLARES_METHOD → gui.event_boards.event_boards_controller.IItemsCache.update (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IItemsCache — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IItemsCache — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IItemsCache.items (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IItemsCache — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IPlayerProgression — DECLARES_METHOD → gui.event_boards.event_boards_controller.IPlayerProgression._isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IPlayerProgression — DECLARES_METHOD → gui.event_boards.event_boards_controller.IPlayerProgression.fromRawData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IPlayerProgression — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.addListener (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.changeState (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.fini (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.getLimits (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.getStateID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.init (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.invalidate (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.login (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.removeListener (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.start (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.stop (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_METHOD → gui.event_boards.event_boards_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.event_boards.event_boards_controller.IWebController — DECLARES_PROPERTY → gui.event_boards.event_boards_controller.IWebController.isStarted (Runtime property descriptor)
- gui.event_boards.event_boards_controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard._LeaderBoard__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard.getExcelItems (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard.getLastLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard.getLeaderboardType (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard.getNextLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard.getPageNumber (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard.getPagesAmount (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard.getRecalculationInterval (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard.getRewards (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.LeaderBoard.setData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.LeaderBoard — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.MISSIONS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard._MyInfoInLeaderBoard__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getBattlesCount (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getClanColor (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getClanTag (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getIsInsideViewsize (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getLastInLeaderboardValue (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP1 (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP2 (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getP3 (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getPageNumber (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.getRank (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_controller.MyInfoInLeaderBoard.setData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.MyInfoInLeaderBoard — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.ResponseCodes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_controller.Response — DECLARES_METHOD → gui.event_boards.event_boards_controller.Response.getCode (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response — DECLARES_METHOD → gui.event_boards.event_boards_controller.Response.getData (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response — DECLARES_METHOD → gui.event_boards.event_boards_controller.Response.getExtraCode (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response — DECLARES_METHOD → gui.event_boards.event_boards_controller.Response.getHeaders (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response — DECLARES_METHOD → gui.event_boards.event_boards_controller.Response.getTxtString (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response — DECLARES_METHOD → gui.event_boards.event_boards_controller.Response.isSuccess (Runtime class dictionary)
- gui.event_boards.event_boards_controller.Response — INHERITS → gui.shared.utils.requesters.abstract._Response (Runtime class __bases__)
- gui.event_boards.event_boards_controller.SET_DATA_STATUS_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_controller._crdt — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_controller._psr — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.event_boards.event_boards_controller — IMPORTS → constants (Runtime module namespace reference)
- gui.event_boards.event_boards_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.event_boards.event_boards_controller — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.event_boards.event_boards_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.event_boards.event_boards_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.event_boards.event_boards_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:06Z | runtime_introspection | Read-only REPL inventory: 276 symbols and 283 relationships.
