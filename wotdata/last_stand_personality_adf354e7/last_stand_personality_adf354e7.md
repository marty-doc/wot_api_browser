# last_stand_personality runtime API

- Module: last_stand_personality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:28Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### last_stand_personality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "BATTLE_CHANNEL", 
    "CTRL_MODE_NAME", 
    "CTRL_TYPE", 
    "ClientLastStandBattleMode", 
    "ClientLastStandHardBattleMode", 
    "ClientLastStandMediumBattleMode", 
    "HAS_DEV_RESOURCES", 
    "ILSQuestsUICache", 
    "KEY_SETTINGS", 
    "LAST_STAND_HANGAR_ALIASES", 
    "LOG_DEBUG", 
    "LSArcadeControlMode", 
    "LSQuestsUICache", 
    "LSSniperControlMode", 
    "LS_BATTLE_CHAT_COMMAND_SETTINGS", 
    "_SM_TYPE", 
    "absolute_import", 
    "addAttackReasonTypesFromExtension", 
    "addBattleChatCommands", 
    "addBattleEventTypesFromExtension", 
    "addDamageInfoCodes", 
    "addDamageResistanceReasonsFromExtension", 
    "checkAbilities", 
    "fini", 
    "g_overrideScaleFormViewsConfig", 
    "init", 
    "initAdditionalGuiTypes", 
    "initBattleCtrlIDs", 
    "initCommonTypes", 
    "initGuiTypes", 
    "initScaleformGuiTypes", 
    "initSquadAssemblerCommonTypes", 
    "initSquadCommonTypes", 
    "last_stand_constants", 
    "ls_battle_constants", 
    "ls_gui_constants", 
    "preInit", 
    "registerAdditionalParams", 
    "registerScaleformBattlePackages", 
    "start"
  ]
}

### last_stand_personality.AccountSettings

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

### last_stand_personality.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.AccountSettings", 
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

### last_stand_personality.BATTLE_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_personality.BATTLE_CHANNEL.isInitialized

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.BATTLE_CHANNEL", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_personality.CTRL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEVELOPMENT", 
    "OPTIONAL", 
    "USUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_personality.ClientLastStandBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_BATTLE_PAGE", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_CLIENT_PRB_ACTION_NAME_SQUAD", 
    "_client_DynamicObjectCacheClass", 
    "_client_LobbyContextMenuOptions", 
    "_client_advancedChatComponent", 
    "_client_arenaDescrClass", 
    "_client_awardControllerHandlers", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_battleChannelController", 
    "_client_battleControllersRepository", 
    "_client_battleEntry", 
    "_client_battleResultStatsCtrlClass", 
    "_client_battleResultsReusables", 
    "_client_bonusTokens", 
    "_client_canSelectPrbEntity", 
    "_client_controlModes", 
    "_client_customizationHangarDisabled", 
    "_client_equipmentItems", 
    "_client_equipmentItemsTooltipMovies", 
    "_client_equipmentTriggers", 
    "_client_gameControllers", 
    "_client_guiItemsCacheInvalidators", 
    "_client_hangarDynamicGuiProvider", 
    "_client_hangarEventBannerType", 
    "_client_hangarPresetsReader", 
    "_client_lobbyRequiredLibraries", 
    "_client_lowPriorityWulfWindows", 
    "_client_messengerServerFormatters", 
    "_client_modeSelectorItemsClass", 
    "_client_platoonLayouts", 
    "_client_platoonSearchViewClass", 
    "_client_platoonViewClass", 
    "_client_platoonWelcomeViewClass", 
    "_client_prbEntityClass", 
    "_client_prbEntryPointClass", 
    "_client_prbSquadEntityClass", 
    "_client_prbSquadEntryPointClass", 
    "_client_readyVehicleCheckers", 
    "_client_selectorColumn", 
    "_client_selectorItemsCreator", 
    "_client_selectorSquadItemsCreator", 
    "_client_sharedControllersRepository", 
    "_client_squadFinderClass", 
    "_client_tokenQuestsSubFormatters", 
    "_client_unitMembersOrderKey", 
    "_client_viewsForMonitoring"
  ], 
  "bases": [
    "last_stand_common.last_stand_constants.LastStandBattleMode"
  ]
}

### last_stand_personality.ClientLastStandBattleMode._client_DynamicObjectCacheClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_LobbyContextMenuOptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_advancedChatComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_arenaDescrClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_awardControllerHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_bannerEntryPointValidatorMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_battleChannelController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_battleControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_battleEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_battleResultStatsCtrlClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_battleResultsReusables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_bonusTokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_canSelectPrbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_controlModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_customizationHangarDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_equipmentItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_equipmentItemsTooltipMovies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_equipmentTriggers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_gameControllers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_guiItemsCacheInvalidators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_hangarDynamicGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_hangarEventBannerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_hangarPresetsReader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_lobbyRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_lowPriorityWulfWindows

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_messengerServerFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_modeSelectorItemsClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_platoonLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_platoonSearchViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_platoonViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_platoonWelcomeViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_prbEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_prbEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_prbSquadEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_prbSquadEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_readyVehicleCheckers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_selectorColumn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_selectorItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_selectorSquadItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_sharedControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_squadFinderClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_tokenQuestsSubFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_unitMembersOrderKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandBattleMode._client_viewsForMonitoring

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

### last_stand_personality.ClientLastStandHardBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_QUEUE_TYPE", 
    "_client_hangarDynamicGuiProvider", 
    "_client_hangarPresetsReader"
  ], 
  "bases": [
    "last_stand_personality.ClientLastStandBattleMode"
  ]
}

### last_stand_personality.ClientLastStandHardBattleMode._client_hangarDynamicGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandHardBattleMode"
}

### last_stand_personality.ClientLastStandHardBattleMode._client_hangarPresetsReader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandHardBattleMode"
}

### last_stand_personality.ClientLastStandMediumBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_QUEUE_TYPE", 
    "_client_hangarDynamicGuiProvider", 
    "_client_hangarPresetsReader"
  ], 
  "bases": [
    "last_stand_personality.ClientLastStandBattleMode"
  ]
}

### last_stand_personality.ClientLastStandMediumBattleMode._client_hangarDynamicGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandMediumBattleMode"
}

### last_stand_personality.ClientLastStandMediumBattleMode._client_hangarPresetsReader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandMediumBattleMode"
}

### last_stand_personality.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### last_stand_personality.ILSQuestsUICache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand_personality.ILSQuestsUICache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.ILSQuestsUICache", 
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
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_quests_ui_cache.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.KEY_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_personality.LAST_STAND_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "LS_BROWSER", 
    "LS_ENTRY_POINT", 
    "LS_HANGAR", 
    "LS_HERO_PREVIEW", 
    "LS_MODULE_INFO", 
    "LS_REWARD_PATH", 
    "LS_VEHICLE_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_personality.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand_personality.LSArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.ArcadeControlMode"
  ]
}

### last_stand_personality.LSArcadeControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.LSArcadeControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/control_modes.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.LSQuestsUICache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_eventsCache", 
    "_onQuestsUpdated", 
    "_onSyncCompleted", 
    "_updateCache", 
    "fini", 
    "getQuests", 
    "onLobbyStarted"
  ], 
  "bases": [
    "last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache"
  ]
}

### last_stand_personality.LSQuestsUICache._onQuestsUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.LSQuestsUICache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_quests_ui_cache.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.LSQuestsUICache._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.LSQuestsUICache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_quests_ui_cache.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand_personality.LSQuestsUICache._updateCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.LSQuestsUICache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_quests_ui_cache.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.LSQuestsUICache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.LSQuestsUICache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_quests_ui_cache.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.LSQuestsUICache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.LSQuestsUICache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_quests_ui_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.LSQuestsUICache.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.LSQuestsUICache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_quests_ui_cache.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.LSSniperControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

### last_stand_personality.LSSniperControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_personality.LSSniperControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/control_modes.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.addAttackReasonTypesFromExtension

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "extAttackReasonType", 
      "personality", 
      "afterDeathBattleFeedbackReasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.addBattleChatCommands

- Kind: function
- Signature: (commands)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "commands"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.addBattleEventTypesFromExtension

- Kind: function
- Signature: (extBattleEventType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extBattleEventType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.addDamageInfoCodes

- Kind: function
- Signature: (infoCodesPerAttackReason, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "infoCodesPerAttackReason", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.addDamageResistanceReasonsFromExtension

- Kind: function
- Signature: (extDmgResistReasonType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extDmgResistReasonType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.checkAbilities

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
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand_personality.fini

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
    "filename": "last_stand/scripts/client/last_stand_personality.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.init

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
    "filename": "last_stand/scripts/client/last_stand_personality.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.initAdditionalGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/register_additional_params.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.initBattleCtrlIDs

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.initCommonTypes

- Kind: function
- Signature: (extConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extConstants", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.initGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.initScaleformGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.initSquadAssemblerCommonTypes

- Kind: function
- Signature: (extConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extConstants", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.initSquadCommonTypes

- Kind: function
- Signature: (extConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extConstants", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.preInit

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
    "filename": "last_stand/scripts/client/last_stand_personality.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.registerAdditionalParams

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/register_additional_params.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.registerScaleformBattlePackages

- Kind: function
- Signature: (guiType, packages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiType", 
      "packages"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_personality.start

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
    "filename": "last_stand/scripts/client/last_stand_personality.py", 
    "first_line": 507, 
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

- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings._getValue (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings._readSection (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings._readUserSection (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings._setValue (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.clearCache (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.clearVersionedRules (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.completeVersionedRules (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.convert (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getBattleHints (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getCounters (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getFavorites (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getFilter (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getFilterDefault (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getFilterDefaults (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getManualData (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getNewbieHints (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getNotificationDefault (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getNotifications (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getSessionSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getSettingsDefault (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getUIFlag (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.isCleanPC (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.rebindKey (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setBattleHints (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setCounters (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setFavorites (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setFilter (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setManualData (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setNewbieHints (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setNotifications (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setSessionSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setUIFlag (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- last_stand_personality.AccountSettings — DECLARES_METHOD → last_stand_personality.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- last_stand_personality.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_personality.BATTLE_CHANNEL — DECLARES_METHOD → last_stand_personality.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- last_stand_personality.BATTLE_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_personality.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_personality.CTRL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_advancedChatComponent (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_arenaDescrClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_awardControllerHandlers (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_battleChannelController (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_battleControllersRepository (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_battleEntry (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_battleResultsReusables (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_bonusTokens (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_canSelectPrbEntity (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_controlModes (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_customizationHangarDisabled (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_equipmentItems (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_equipmentItemsTooltipMovies (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_equipmentTriggers (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_gameControllers (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_guiItemsCacheInvalidators (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_platoonLayouts (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_platoonSearchViewClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_platoonViewClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_prbEntityClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_readyVehicleCheckers (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_selectorColumn (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_squadFinderClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_tokenQuestsSubFormatters (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_unitMembersOrderKey (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandBattleMode._client_viewsForMonitoring (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode — INHERITS → last_stand_common.last_stand_constants.LastStandBattleMode (Runtime class __bases__)
- last_stand_personality.ClientLastStandHardBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandHardBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- last_stand_personality.ClientLastStandHardBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandHardBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- last_stand_personality.ClientLastStandHardBattleMode — INHERITS → last_stand_personality.ClientLastStandBattleMode (Runtime class __bases__)
- last_stand_personality.ClientLastStandMediumBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandMediumBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- last_stand_personality.ClientLastStandMediumBattleMode — DECLARES_PROPERTY → last_stand_personality.ClientLastStandMediumBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- last_stand_personality.ClientLastStandMediumBattleMode — INHERITS → last_stand_personality.ClientLastStandBattleMode (Runtime class __bases__)
- last_stand_personality.ILSQuestsUICache — DECLARES_METHOD → last_stand_personality.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand_personality.ILSQuestsUICache — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand_personality.LAST_STAND_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_personality.LSArcadeControlMode — DECLARES_METHOD → last_stand_personality.LSArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- last_stand_personality.LSArcadeControlMode — INHERITS → AvatarInputHandler.control_modes.ArcadeControlMode (Runtime class __bases__)
- last_stand_personality.LSQuestsUICache — DECLARES_METHOD → last_stand_personality.LSQuestsUICache._onQuestsUpdated (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache — DECLARES_METHOD → last_stand_personality.LSQuestsUICache._onSyncCompleted (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache — DECLARES_METHOD → last_stand_personality.LSQuestsUICache._updateCache (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache — DECLARES_METHOD → last_stand_personality.LSQuestsUICache.fini (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache — DECLARES_METHOD → last_stand_personality.LSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache — DECLARES_METHOD → last_stand_personality.LSQuestsUICache.onLobbyStarted (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache — INHERITS → last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache (Runtime class __bases__)
- last_stand_personality.LSSniperControlMode — DECLARES_METHOD → last_stand_personality.LSSniperControlMode.handleKeyEvent (Runtime class dictionary)
- last_stand_personality.LSSniperControlMode — INHERITS → AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- last_stand_personality — IMPORTS → last_stand.gui.battle_control.ls_battle_constants (Runtime module namespace reference)
- last_stand_personality — IMPORTS → last_stand.gui.ls_gui_constants (Runtime module namespace reference)
- last_stand_personality — IMPORTS → last_stand_common.last_stand_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:28Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 128 relationships.
