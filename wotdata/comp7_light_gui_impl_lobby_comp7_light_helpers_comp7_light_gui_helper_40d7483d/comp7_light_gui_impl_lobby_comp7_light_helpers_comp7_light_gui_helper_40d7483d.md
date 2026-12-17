# comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper runtime API

- Module: comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:08Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AccountSettings", 
    "COMP7_LIGHT_LAST_SEASON", 
    "COMP7_LIGHT_UI_SECTION", 
    "IComp7LightController", 
    "absolute_import", 
    "dependency", 
    "isComp7LightIntroShouldBeShown", 
    "updateComp7LightLastSeason"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings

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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings", 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.COMP7_LIGHT_LAST_SEASON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.COMP7_LIGHT_UI_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.isComp7LightIntroShouldBeShown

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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.updateComp7LightLastSeason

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._getValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._readSection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._readUserSection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings._setValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearCache (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.convert (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getCounters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFavorites (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getManualData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getNotifications (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.rebindKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setCounters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setFavorites (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setFilter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setManualData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setNotifications (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:08Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 79 relationships.
