# comp7_light.gui.game_control.comp7_light_progression_controller runtime API

- Module: comp7_light.gui.game_control.comp7_light_progression_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:49Z
- Symbols: 168
- Resources: 0

## Runtime symbols

### comp7_light.gui.game_control.comp7_light_progression_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountSettings", 
    "BaseProgressionWithBattleQuests", 
    "COMP7_LIGHT_PROGRESSION_POINTS_SEEN", 
    "COMP7_LIGHT_UI_SECTION", 
    "Comp7LightProgressionController", 
    "Comp7LightQuests", 
    "Event", 
    "IComp7LightProgressionController", 
    "IEventsCache", 
    "ProgressionOnConfig", 
    "ProgressionOnTokensController", 
    "_QuestInListContainer", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "getNonQuestBonuses", 
    "lzip", 
    "typing"
  ]
}

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings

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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings", 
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

### comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PROGRESSION_FILTER_FUNC_KEY", 
    "_getQuestContainer", 
    "getBattleQuestData", 
    "getProgressionData", 
    "setSettings"
  ], 
  "bases": [
    "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
  ]
}

### comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests._getQuestContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.getBattleQuestData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.COMP7_LIGHT_PROGRESSION_POINTS_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.COMP7_LIGHT_UI_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getQuestContainer"
  ], 
  "bases": [
    "comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests"
  ]
}

### comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController._getQuestContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightQuests

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer"
  ]
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "getCurPoints", 
    "getCurrentStageData", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "getProgressionLevelsData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getCurrentStageData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgressionLevelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.progressionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getPointsForLevel", 
    "_getStages", 
    "fini", 
    "getCurrentStageData", 
    "getProgressionLevelsData", 
    "isEnabled", 
    "isFinished", 
    "setSettings"
  ], 
  "bases": [
    "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
  ]
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig._getPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig._getStages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.getCurrentStageData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.getProgressionLevelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ProgressionOnTokensController__onTokensUpdate", 
    "_cachePoints", 
    "_eventsCache", 
    "_getCachedPoints", 
    "_getPointsForLevel", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "progressionToken", 
    "saveCurPoints"
  ], 
  "bases": [
    "comp7_light.skeletons.gui.game_control.IComp7LightProgressionController"
  ]
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._ProgressionOnTokensController__onTokensUpdate

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._cachePoints

- Kind: method
- Signature: (self, curPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._getCachedPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._getPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.progressionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController"
}

### comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_eventsCache", 
    "_filterFunc", 
    "getQuests", 
    "getQuestsOrder", 
    "setQuestsIds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer._filterFunc

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.getQuestsOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.setQuestsIds

- Kind: method
- Signature: (self, questsIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questsIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_progression_controller.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.g_playerEvents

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

### comp7_light.gui.game_control.comp7_light_progression_controller.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_progression_controller.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]\n\nReturn a list of tuples, where each tuple contains the i-th element\nfrom each of the argument sequences.  The returned list is truncated\nin length to the length of the shortest argument sequence.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._getValue (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._readSection (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._readUserSection (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings._setValue (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearCache (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.convert (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getCounters (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFavorites (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilter (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getManualData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getNotifications (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.rebindKey (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setCounters (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setFavorites (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setFilter (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setManualData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setNotifications (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests._getQuestContainer (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.getBattleQuestData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.getProgressionData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests.setSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests — INHERITS → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController._getQuestContainer (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightProgressionController — INHERITS → comp7_light.gui.game_control.comp7_light_progression_controller.BaseProgressionWithBattleQuests (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.Comp7LightQuests — INHERITS → comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getCurPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getCurrentStageData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getPrevPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgressionData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.init (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.saveCurPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.setSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.isEnabled (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.isFinished (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController.progressionToken (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IComp7LightProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.clear (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActions (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getCompensation (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getEvents (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getGroups (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getItemAction (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getRentAction (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.init (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.start (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.stop (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.update (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.isStarted (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.prefetcher (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.questsProgress (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig._getPointsForLevel (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig._getStages (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.getCurrentStageData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.setSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.isEnabled (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig.isFinished (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnConfig — INHERITS → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._ProgressionOnTokensController__onTokensUpdate (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._cachePoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._getCachedPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController._getPointsForLevel (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.init (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController.progressionToken (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_progression_controller.ProgressionOnTokensController — INHERITS → comp7_light.skeletons.gui.game_control.IComp7LightProgressionController (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer._filterFunc (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.getQuests (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.getQuestsOrder (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer.setQuestsIds (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_progression_controller._QuestInListContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_progression_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- comp7_light.gui.game_control.comp7_light_progression_controller — IMPORTS → Event (Runtime module namespace reference)
- comp7_light.gui.game_control.comp7_light_progression_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.game_control.comp7_light_progression_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:49Z | runtime_introspection | Read-only REPL inventory: 168 symbols and 166 relationships.
