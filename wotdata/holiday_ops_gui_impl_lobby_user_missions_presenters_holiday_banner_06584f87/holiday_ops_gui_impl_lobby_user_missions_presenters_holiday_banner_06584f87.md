# holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner runtime API

- Module: holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:54Z
- Symbols: 171
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AccountSettings", 
    "CustomEventBanner", 
    "Event", 
    "EventBannerState", 
    "EventBannersContainer", 
    "HOEntryPointBannerTooltip", 
    "HoHangarBannerModel", 
    "HolidayEventBanner", 
    "HolidayOps", 
    "IEventsService", 
    "IHolidayOpsController", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "dependency", 
    "getHOGeneralConfig", 
    "setHolidayOpsSetting", 
    "time_utils"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fillModel", 
    "getPluginPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/custom_event_banner.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner.getPluginPath

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/custom_event_banner.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/constants/event_banner_state.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_HOEntryPointBannerTooltip__hoController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRewards", 
    "_onLoading", 
    "_pickState", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._fillRewards

- Kind: method
- Signature: (self, tx, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tx", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ho_entry_point_banner_tooltip.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ho_entry_point_banner_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._pickState

- Kind: method
- Signature: (self, level, currentPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "level", 
      "currentPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ho_entry_point_banner_tooltip.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getCurrentPoints", 
    "getIsRomanNumbersAllowed", 
    "getLevel", 
    "getMaxPoints", 
    "getPosition", 
    "onClick", 
    "setCurrentPoints", 
    "setIsRomanNumbersAllowed", 
    "setLevel", 
    "setMaxPoints", 
    "setPosition"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model.EventBannerModel"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getIsRomanNumbersAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getMaxPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setCurrentPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setIsRomanNumbersAllowed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setMaxPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setPosition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "NAME", 
    "_HolidayEventBanner__eventsService", 
    "_HolidayEventBanner__hoController", 
    "_HolidayEventBanner__onServerSettingsChanged", 
    "_HolidayEventBanner__onUpdate", 
    "createToolTipContent", 
    "fillModel", 
    "getPluginPath", 
    "isEntryPointAvailable", 
    "onAppear", 
    "onAppearAnimationPlayed", 
    "onDisappear", 
    "onUpdateFinished", 
    "onVisibilityChanged", 
    "playAppearAnim", 
    "prepare", 
    "startPersistentListening", 
    "stopPersistentListening"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.custom_event_banner.CustomEventBanner"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner._HolidayEventBanner__onServerSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner._HolidayEventBanner__onUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.getPluginPath

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.isEntryPointAvailable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.stopPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayOps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.getHOGeneralConfig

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.setHolidayOpsSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 290, 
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

- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._readSection (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._readUserSection (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearCache (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.convert (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getCounters (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFavorites (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getManualData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.rebindKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setCounters (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setFavorites (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setFilter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setManualData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner.getPluginPath (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.events (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._fillRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._pickState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getCurrentPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getIsRomanNumbersAllowed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getMaxPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getPosition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setCurrentPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setIsRomanNumbersAllowed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setMaxPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setPosition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model.EventBannerModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner._HolidayEventBanner__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner._HolidayEventBanner__onUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.getPluginPath (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.isEntryPointAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onAppear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onDisappear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.startPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.stopPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.playAppearAnim (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.custom_event_banner.CustomEventBanner (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.getEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.getEntryData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.startListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.stopListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.updateEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:54Z | runtime_introspection | Read-only REPL inventory: 171 symbols and 169 relationships.
