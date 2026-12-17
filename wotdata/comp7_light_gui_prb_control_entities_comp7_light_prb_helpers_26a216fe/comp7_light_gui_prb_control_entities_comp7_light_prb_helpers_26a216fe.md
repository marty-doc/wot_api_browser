# comp7_light.gui.prb_control.entities.comp7_light_prb_helpers runtime API

- Module: comp7_light.gui.prb_control.entities.comp7_light_prb_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:22Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountSettings", 
    "COMP7_HANGAR_ALIAS", 
    "Comp7LightPrbAction", 
    "Comp7LightViewPresenter", 
    "GUI_START_BEHAVIOR", 
    "IComp7LightController", 
    "ISettingsCore", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "WindowLayer", 
    "absolute_import", 
    "adisp", 
    "comp7_light_events", 
    "createComp7LightSquad", 
    "dependency", 
    "isComp7LightIntroShouldBeShown", 
    "selectComp7Light", 
    "sf_lobby"
  ]
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings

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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.COMP7_HANGAR_ALIAS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightPrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSquadSize"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbAction"
  ]
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightPrbAction.getSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightPrbAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/base/ctx.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7LightViewPresenter__app", 
    "_Comp7LightViewPresenter__comp7LightCtrl", 
    "_Comp7LightViewPresenter__isHangarViewLoaded", 
    "_Comp7LightViewPresenter__isViewShown", 
    "_Comp7LightViewPresenter__onViewLoaded", 
    "_Comp7LightViewPresenter__settingsCore", 
    "_Comp7LightViewPresenter__showView", 
    "_Comp7LightViewPresenter__subscribe", 
    "_Comp7LightViewPresenter__unsubscribe", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__isHangarViewLoaded

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__isViewShown

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__onViewLoaded

- Kind: method
- Signature: (self, view, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__showView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.GUI_START_BEHAVIOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController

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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore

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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore"
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore", 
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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.PrbAction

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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.WindowLayer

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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.createComp7LightSquad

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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.isComp7LightIntroShouldBeShown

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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.selectComp7Light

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

### comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.sf_lobby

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

- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._getValue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._readSection (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings._setValue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.clearCache (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.convert (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getCounters (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getFilter (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getManualData (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setCounters (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setFilter (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setManualData (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightPrbAction — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightPrbAction.getSquadSize (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightPrbAction — INHERITS → gui.prb_control.entities.base.ctx.PrbAction (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__isHangarViewLoaded (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__isViewShown (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__onViewLoaded (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__showView (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__subscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__unsubscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter._Comp7LightViewPresenter__app (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.Comp7LightViewPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.applySetting (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.applySettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.applyStorages (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.clear (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.clearStorages (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.confirmChanges (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.getApplyMethod (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.getSetting (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.isSettingChanged (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.packSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.previewSetting (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.revertSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_METHOD → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.interfaceScale (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.isReady (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.options (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.serverSettings (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore.storages (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers — IMPORTS → adisp (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers — IMPORTS → comp7_light.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.comp7_light_prb_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:22Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 120 relationships.
