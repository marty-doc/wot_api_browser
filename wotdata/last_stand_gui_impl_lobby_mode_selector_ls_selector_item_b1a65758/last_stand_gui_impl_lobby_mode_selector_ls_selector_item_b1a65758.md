# last_stand.gui.impl.lobby.mode_selector.ls_selector_item runtime API

- Module: last_stand.gui.impl.lobby.mode_selector.ls_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:41Z
- Symbols: 213
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AccountSettings", 
    "AccountSettingsKeys", 
    "BATTLE_PASS_SEASON_ID", 
    "BattlePassState", 
    "GUI_SETTINGS", 
    "IBattlePassController", 
    "ILSController", 
    "LSSelectorItem", 
    "LS_INFO_PAGE_KEY", 
    "MODE_SELECTOR_BATTLE_PASS_SHOWN", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRewardID", 
    "PERFORMANCE_MAP", 
    "PerformanceGroup", 
    "PerformanceRiskEnum", 
    "R", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getFormattedTimeLeft", 
    "getSettings", 
    "resetBattlePassStateForItem", 
    "showBrowserOverlayView", 
    "time_utils", 
    "typing"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings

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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings", 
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

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.BATTLE_PASS_SEASON_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.BattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NEW", 
    "NONE", 
    "STATIC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController"
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_LSSelectorItem__getEndDate", 
    "_LSSelectorItem__onEventUpdate", 
    "_LSSelectorItem__setBattlePassState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isInfoIconVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "bpController", 
    "calendarTooltipText", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/mode_selector/ls_selector_item.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__onEventUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/mode_selector/ls_selector_item.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__setBattlePassState

- Kind: method
- Signature: (self, itemVM)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemVM"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/mode_selector/ls_selector_item.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/mode_selector/ls_selector_item.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/mode_selector/ls_selector_item.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/mode_selector/ls_selector_item.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.calendarTooltipText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.handleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/mode_selector/ls_selector_item.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.handleInfoPageClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/mode_selector/ls_selector_item.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem"
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LS_INFO_PAGE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.MODE_SELECTOR_BATTLE_PASS_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem"
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem"
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem"
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorRewardID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceRiskEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LAST_STAND_BATTLE_PAGE", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.getFormattedTimeLeft

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seconds"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "ls26.2_keys_EU"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.resetBattlePassStateForItem

- Kind: function
- Signature: (itemVM)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemVM"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/__init__.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.mode_selector.ls_selector_item.showBrowserOverlayView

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._readSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._readUserSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings._setValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.clearVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.completeVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.convert (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getBattleHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getCounters (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFavorites (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilterDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getFilterDefaults (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getManualData (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNewbieHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNotificationDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getNotifications (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getSettingsDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getUIFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.isCleanPC (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.rebindKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setBattleHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setCounters (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setFavorites (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setManualData (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setNewbieHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setNotifications (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setUIFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.BattlePassState — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.activateChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFreePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRewardLogic (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonID (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonNum (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSingleAward (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getStylesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasExtra (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isBought (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChapterExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isExtraChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isFinalLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isHoliday (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isPaused (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isRareLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isValidBattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.takeAllRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__getEndDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__onEventUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._LSSelectorItem__setBattlePassState (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._isInfoIconVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._onDisposing (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem._onInitializing (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.handleClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.handleInfoPageClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — DECLARES_PROPERTY → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.calendarTooltipText (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — DECLARES_PROPERTY → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem.isSelectable (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.LSSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.ModeSelectorRewardID — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.PerformanceRiskEnum — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.impl.lobby.mode_selector.ls_selector_item — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:41Z | runtime_introspection | Read-only REPL inventory: 213 symbols and 210 relationships.
