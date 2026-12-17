# holiday_ops.helpers.ho_resource_collecting_helper runtime API

- Module: holiday_ops.helpers.ho_resource_collecting_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:22Z
- Symbols: 284
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.ho_resource_collecting_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "AccountSettings", 
    "AnimStoppingReasons", 
    "AsyncEvent", 
    "AsyncReturn", 
    "AsyncScope", 
    "BigWorld", 
    "BrokenPromiseError", 
    "CONST_CONTAINER", 
    "CallbackDelayer", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "Event", 
    "EventManager", 
    "HOObjects", 
    "HolidayOpsObjectStateObserver", 
    "IFriendServiceController", 
    "IHangarSpace", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "ISettingsCore", 
    "LAST_LOGGED_SERVER_DAY", 
    "Resource", 
    "ResourceCollectingHelper", 
    "ResourcesEvent", 
    "SECONDS_IN_DAY", 
    "SyncDataKeys", 
    "SystemMessages", 
    "_logger", 
    "absolute_import", 
    "decorators", 
    "dependency", 
    "division", 
    "g_eventBus", 
    "g_playerEvents", 
    "getAvgResourcesByCollecting", 
    "getCollectingCooldownTime", 
    "getCollectingDescr", 
    "getHOResourceCollectingConfig", 
    "getLobbyStateMachine", 
    "getNextCollectingDescr", 
    "getPossibleResourcesByCollectingFromFriend", 
    "getResourceCollectings", 
    "getSkippedDays", 
    "ho_time_utils", 
    "isCollectingAvailable", 
    "isExtraCollectingAvailable", 
    "logging", 
    "partial", 
    "time_utils", 
    "typing", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings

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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.AnimStoppingReasons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CHANGE_OBJECT", 
    "CLEAR", 
    "_CONST_CONTAINER__keyByValue"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope.registerObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER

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

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.EVENT_BUS_SCOPE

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

### holiday_ops.helpers.ho_resource_collecting_helper.Enum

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

### holiday_ops.helpers.ho_resource_collecting_helper.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.Enum", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.Event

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

### holiday_ops.helpers.ho_resource_collecting_helper.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.Event", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.EventManager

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

### holiday_ops.helpers.ho_resource_collecting_helper.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.EventManager", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.EventManager"
}

### holiday_ops.helpers.ho_resource_collecting_helper.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.EventManager", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.onEnterState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.onExitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache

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

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache"
}

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache"
}

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore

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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.LAST_LOGGED_SERVER_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.ho_resource_collecting_helper.Resource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AMBER", 
    "ANYRESOURCE", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CollectingStates", 
    "_ResourceCollectingHelper__RESOURCE_ORDER", 
    "_ResourceCollectingHelper__VFX_TRIGGER_TEMPLATE", 
    "_ResourceCollectingHelper__friendService", 
    "_ResourceCollectingHelper__getCurrentState", 
    "_ResourceCollectingHelper__handleTimers", 
    "_ResourceCollectingHelper__hangarSpace", 
    "_ResourceCollectingHelper__itemsCache", 
    "_ResourceCollectingHelper__on3DCooldownEnd", 
    "_ResourceCollectingHelper__onClientUpdated", 
    "_ResourceCollectingHelper__onCollectingCooldownEnd", 
    "_ResourceCollectingHelper__onFriendHangarEnter", 
    "_ResourceCollectingHelper__onFriendHangarExit", 
    "_ResourceCollectingHelper__onFriendResourceCollected", 
    "_ResourceCollectingHelper__onObjectStateChanged", 
    "_ResourceCollectingHelper__onResourceCollected", 
    "_ResourceCollectingHelper__onSpaceCreate", 
    "_ResourceCollectingHelper__releaseAsync", 
    "_ResourceCollectingHelper__sendMenuResourcesLock", 
    "_ResourceCollectingHelper__settingsCore", 
    "_ResourceCollectingHelper__startAnim", 
    "_ResourceCollectingHelper__switchState", 
    "_ResourceCollectingHelper__wait", 
    "clear", 
    "collect", 
    "getInitial3DState", 
    "onLobbyInited", 
    "setIsCollectingAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__getCurrentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__handleTimers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "friendSwitching"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__on3DCooldownEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onCollectingCooldownEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendHangarEnter

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendHangarExit

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendResourceCollected

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onObjectStateChanged

- Kind: method
- Signature: (self, objectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onResourceCollected

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__releaseAsync

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__sendMenuResourcesLock

- Kind: method
- Signature: (self, lock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__startAnim

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__switchState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isInit"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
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

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.collect

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.getInitial3DState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.onLobbyInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.setIsCollectingAvailable

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.ResourcesEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FRIEND_RESOURCE_COLLECTED", 
    "RESOURCE_COLLECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.SECONDS_IN_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.helpers.ho_resource_collecting_helper.SyncDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### holiday_ops.helpers.ho_resource_collecting_helper.g_playerEvents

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

### holiday_ops.helpers.ho_resource_collecting_helper.getAvgResourcesByCollecting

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.getCollectingCooldownTime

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.getCollectingDescr

- Kind: function
- Signature: (config=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.getHOResourceCollectingConfig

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.getLobbyStateMachine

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

### holiday_ops.helpers.ho_resource_collecting_helper.getNextCollectingDescr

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.getPossibleResourcesByCollectingFromFriend

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.getResourceCollectings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "resourceType", 
      "isExtraCollect", 
      "config"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.getSkippedDays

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.isCollectingAvailable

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.isExtraCollectingAvailable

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_resource_collecting_helper.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_resource_collecting_helper.wg_async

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

### holiday_ops.helpers.ho_resource_collecting_helper.wg_await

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

- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._getValue (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._readSection (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._readUserSection (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._setValue (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearCache (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.convert (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getCounters (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFavorites (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilter (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getManualData (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.rebindKey (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setCounters (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setFavorites (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setFilter (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setManualData (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.AnimStoppingReasons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent._cancel (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.is_set (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.set (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.wait (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope.registerObject (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.ALL (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.getIterator (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.hasKey (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.hasValue (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.delayCallback (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.stopCallback (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.Enum — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.Enum._convert (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.EventManager — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.EventManager.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.EventManager — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.EventManager.register (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.EventManager — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.Event — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.Event.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — DECLARES_PROPERTY → holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__getCurrentState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__handleTimers (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__on3DCooldownEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onClientUpdated (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onCollectingCooldownEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendHangarEnter (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendHangarExit (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendResourceCollected (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onObjectStateChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onResourceCollected (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onSpaceCreate (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__releaseAsync (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__sendMenuResourcesLock (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__startAnim (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__switchState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__wait (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.collect (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.getInitial3DState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — DECLARES_METHOD → holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.setIsCollectingAvailable (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourcesEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.Resource — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.SyncDataKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.helpers.ho_resource_collecting_helper — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- holiday_ops.helpers.ho_resource_collecting_helper — IMPORTS → BigWorld (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper — IMPORTS → holiday_ops.helpers.ho_time_utils (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:22Z | runtime_introspection | Read-only REPL inventory: 284 symbols and 275 relationships.
