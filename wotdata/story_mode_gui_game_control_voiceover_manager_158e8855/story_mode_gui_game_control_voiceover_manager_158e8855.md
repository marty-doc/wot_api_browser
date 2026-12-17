# story_mode.gui.game_control.voiceover_manager runtime API

- Module: story_mode.gui.game_control.voiceover_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:03Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### story_mode.gui.game_control.voiceover_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "Event", 
    "IS_DEVELOPMENT", 
    "IVoiceoverManager", 
    "SOUND", 
    "SoundGroups", 
    "VoiceoverManager", 
    "WWISE", 
    "_UPDATE_PERIOD", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "i18n", 
    "partial", 
    "typing"
  ]
}

### story_mode.gui.game_control.voiceover_manager.AccountSettings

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

### story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.AccountSettings", 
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

### story_mode.gui.game_control.voiceover_manager.Event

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

### story_mode.gui.game_control.voiceover_manager.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.Event", 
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

### story_mode.gui.game_control.voiceover_manager.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "currentCtx", 
    "currentSubtitle", 
    "isPlaying", 
    "playVoiceover", 
    "stopVoiceover"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.currentCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.IVoiceoverManager"
}

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.currentSubtitle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.IVoiceoverManager"
}

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.IVoiceoverManager"
}

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.playVoiceover

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.IVoiceoverManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "voiceoverId", 
      "ctx", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/voiceover_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.stopVoiceover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.IVoiceoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/voiceover_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_callbackId", 
    "_currentCtx", 
    "_currentSound", 
    "_currentSubtitle", 
    "_delay", 
    "_onAvatarBecomeNonPlayer", 
    "_onEndCallbackId", 
    "_onEndEvent", 
    "_soundMarkerHandler", 
    "_update", 
    "currentCtx", 
    "currentSubtitle", 
    "fini", 
    "init", 
    "isPlaying", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onStarted", 
    "onStopped", 
    "onSubtitleHide", 
    "onSubtitleShow", 
    "playVoiceover", 
    "stopVoiceover"
  ], 
  "bases": [
    "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
  ]
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager._onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager._onEndEvent

- Kind: method
- Signature: (self, onEnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onEnd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager._soundMarkerHandler

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.currentCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.currentSubtitle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager"
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.playVoiceover

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "voiceoverId", 
      "ctx", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager.VoiceoverManager.stopVoiceover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.voiceover_manager.VoiceoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/voiceover_manager.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.voiceover_manager._UPDATE_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### story_mode.gui.game_control.voiceover_manager.g_playerEvents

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

### story_mode.gui.game_control.voiceover_manager.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings._getValue (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings._readSection (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings._readUserSection (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings._setValue (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.clearCache (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.clearVersionedRules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.completeVersionedRules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.convert (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getBattleHints (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getCounters (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getFavorites (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilter (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilterDefault (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getFilterDefaults (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getManualData (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getNewbieHints (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getNotificationDefault (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getNotifications (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getSessionSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getSettingsDefault (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getUIFlag (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.isCleanPC (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.rebindKey (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setBattleHints (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setCounters (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setFavorites (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setFilter (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setManualData (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setNewbieHints (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setNotifications (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setSessionSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setSettings (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setUIFlag (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.Event — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.Event.clear (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.playVoiceover (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.stopVoiceover (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager — DECLARES_PROPERTY → story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.currentCtx (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager — DECLARES_PROPERTY → story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.currentSubtitle (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager — DECLARES_PROPERTY → story_mode.gui.game_control.voiceover_manager.IVoiceoverManager.isPlaying (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.IVoiceoverManager — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.SOUND — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager._onAvatarBecomeNonPlayer (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager._onEndEvent (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager._soundMarkerHandler (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager._update (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager.fini (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager.init (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager.onDisconnected (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager.playVoiceover (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_METHOD → story_mode.gui.game_control.voiceover_manager.VoiceoverManager.stopVoiceover (Runtime class dictionary)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_PROPERTY → story_mode.gui.game_control.voiceover_manager.VoiceoverManager.currentCtx (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_PROPERTY → story_mode.gui.game_control.voiceover_manager.VoiceoverManager.currentSubtitle (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — DECLARES_PROPERTY → story_mode.gui.game_control.voiceover_manager.VoiceoverManager.isPlaying (Runtime property descriptor)
- story_mode.gui.game_control.voiceover_manager.VoiceoverManager — INHERITS → story_mode.skeletons.voiceover_controller.IVoiceoverManager (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.voiceover_manager — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- story_mode.gui.game_control.voiceover_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- story_mode.gui.game_control.voiceover_manager — IMPORTS → SoundGroups (Runtime module namespace reference)
- story_mode.gui.game_control.voiceover_manager — IMPORTS → WWISE (Runtime module namespace reference)
- story_mode.gui.game_control.voiceover_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.game_control.voiceover_manager — IMPORTS → helpers.i18n (Runtime module namespace reference)
- story_mode.gui.game_control.voiceover_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:03Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 88 relationships.
