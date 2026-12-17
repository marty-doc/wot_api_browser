# gui.impl.lobby.seniority_awards.seniority_awards_helper runtime API

- Module: gui.impl.lobby.seniority_awards.seniority_awards_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:14Z
- Symbols: 163
- Resources: 0

## Runtime symbols

### gui.impl.lobby.seniority_awards.seniority_awards_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "CompensationTooltipContent", 
    "DEF_COMPENSATION_PRESENTERS", 
    "GameEvent", 
    "ISeniorityAwardsController", 
    "ISettingsCore", 
    "LootBoxCompensationTooltipModel", 
    "LootBoxViewEvents", 
    "NotificationPriorityLevel", 
    "R", 
    "SeniorityAwards", 
    "SeniorityAwardsStorageKeys", 
    "SystemMessages", 
    "VehicleCompensationTooltipContent", 
    "ViewFlags", 
    "_closeLootBoxWindows", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "fireCloseToHangar", 
    "formatRewardCategoryForUI", 
    "g_eventBus", 
    "getLootboxRendererModelPresenter", 
    "getRewardCategoryForUI", 
    "getRewardRendererModelPresenter", 
    "getRewardTooltipContent", 
    "getVehicleCD", 
    "isSeniorityAwardsSystemNotificationShowed", 
    "isWelcomeScreenNeeded", 
    "logging", 
    "markWelcomeScreenShown", 
    "playSound", 
    "setSeniorityAwardEventStateSetting", 
    "setSeniorityAwardsServerSetting", 
    "showRestrictedSysMessage", 
    "showVehicleSelectionMultipleTokensError", 
    "showVehicleSelectionTimeoutError"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings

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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/compensation_tooltip.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "completedQuests", 
      "regexp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore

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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getCountBefore", 
    "getIconAfter", 
    "getIconBefore", 
    "getLabelAfter", 
    "getLabelBefore", 
    "getTooltipType", 
    "setBonusName", 
    "setCountBefore", 
    "setIconAfter", 
    "setIconBefore", 
    "setLabelAfter", 
    "setLabelBefore", 
    "setTooltipType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getCountBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getIconAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getIconBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getLabelAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getLabelBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getTooltipType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setCountBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setIconAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setIconBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setLabelAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setLabelBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setTooltipType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxViewEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BENGAL_FIRE_OFF", 
    "ENTRY_VIEW_ENTER", 
    "ENTRY_VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.SeniorityAwards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FIRST_BANNER_ENTERING_MADE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_WELCOME_SCREEN_SHOWN", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.SeniorityAwardsStorageKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SENIORITY_AWARDS_ON_PAUSE_NOTIFICATION_SHOWED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/compensation_tooltip.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent"
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper._closeLootBoxWindows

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
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper._logger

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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.fireCloseToHangar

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
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.formatRewardCategoryForUI

- Kind: function
- Signature: (category, testGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "category", 
      "testGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.getLootboxRendererModelPresenter

- Kind: function
- Signature: (reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reward"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.getRewardCategoryForUI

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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.getRewardRendererModelPresenter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "reward", 
      "presenters", 
      "compensationPresenters", 
      "defPresenter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter>"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/rewards_helper.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.getRewardTooltipContent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.getVehicleCD

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.isSeniorityAwardsSystemNotificationShowed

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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.isWelcomeScreenNeeded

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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.markWelcomeScreenShown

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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_sounds.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.setSeniorityAwardEventStateSetting

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.setSeniorityAwardsServerSetting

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

### gui.impl.lobby.seniority_awards.seniority_awards_helper.showRestrictedSysMessage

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
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.showVehicleSelectionMultipleTokensError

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
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_helper.showVehicleSelectionTimeoutError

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
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 107, 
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

- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getBonusName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getCountBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getIconAfter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getIconBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getLabelAfter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getLabelBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getTooltipType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setBonusName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setCountBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setIconAfter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setIconBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setLabelAfter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setLabelBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setTooltipType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxViewEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.SeniorityAwardsStorageKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.SeniorityAwards — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent — INHERITS → gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.seniority_awards.seniority_awards_helper — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_helper — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_helper — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:14Z | runtime_introspection | Read-only REPL inventory: 163 symbols and 150 relationships.
