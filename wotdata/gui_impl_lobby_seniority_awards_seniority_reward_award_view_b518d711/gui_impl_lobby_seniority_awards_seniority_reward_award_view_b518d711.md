# gui.impl.lobby.seniority_awards.seniority_reward_award_view runtime API

- Module: gui.impl.lobby.seniority_awards.seniority_reward_award_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:16Z
- Symbols: 225
- Resources: 0

## Runtime symbols

### gui.impl.lobby.seniority_awards.seniority_reward_award_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "AccountSettings", 
    "BlueprintScreenTooltips", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISeniorityAwardsController", 
    "LobbyNotificationWindow", 
    "R", 
    "SENIORITY_AWARDS_COINS_REMINDER_SHOWN_TIMESTAMP", 
    "SENIORITY_REWARD_SOUND_SPACE", 
    "SeniorityAwardsTooltip", 
    "SeniorityRewardAwardView", 
    "SeniorityRewardAwardViewModel", 
    "SeniorityRewardAwardWindow", 
    "ShopOnOpenState", 
    "TOOLTIPS_CONSTANTS", 
    "ViewImpl", 
    "ViewSettings", 
    "WDR_CURRENCY", 
    "WindowLayer", 
    "_AT_BADGE", 
    "_AT_NICKNAME_BADGE", 
    "_BONUSES_ORDER", 
    "_BT_BADGE", 
    "_BT_NICKNAME_BADGE", 
    "_EXCLUDED_BONUSES", 
    "_T50_2_STYLE_NAME", 
    "_keySortOrder", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "collectSeniorityAwardViewClass", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "dependency", 
    "getPlayerSeniorityAwardsUrl", 
    "getRewardCategoryForUI", 
    "getRewardTooltipContent", 
    "getSeniorityAwardsBonuses", 
    "getVehicleCD", 
    "isWelcomeScreenNeeded", 
    "logging", 
    "markWelcomeScreenShown", 
    "showShop", 
    "time_utils"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TOOLTIP_BLUEPRINT", 
    "TOOLTIP_BLUEPRINT_CONVERT_COUNT", 
    "TOOLTIP_BLUEPRINT_ITEM_PLACE", 
    "TOOLTIP_XP_DISCOUNT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_tooltips.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parent", 
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SENIORITY_AWARDS_COINS_REMINDER_SHOWN_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SENIORITY_REWARD_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SeniorityAwardsTooltip__seniorityAwardsCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip._onLoading

- Kind: method
- Signature: (self, category, maxCategory, years)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "maxCategory", 
      "years"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/tooltip/seniority_awards_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_SeniorityRewardAwardView__getBackportTooltipData", 
    "_SeniorityRewardAwardView__itemsCache", 
    "_SeniorityRewardAwardView__lobbyContext", 
    "_SeniorityRewardAwardView__onOpenBtnClick", 
    "_SeniorityRewardAwardView__onSettingsChange", 
    "_SeniorityRewardAwardView__onShopBtnClick", 
    "_SeniorityRewardAwardView__seniorityAwardsCtrl", 
    "_SeniorityRewardAwardView__setBonuses", 
    "_SeniorityRewardAwardView__setSpecialCurrency", 
    "_SeniorityRewardAwardView__updateBonuses", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getExtraBonuses", 
    "_getShopOnOpenState", 
    "_needBlockShopTransition", 
    "_onLoaded", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onOpenBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onShopBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setBonuses

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setSpecialCurrency

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__updateBonuses

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getExtraBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getShopOnOpenState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._needBlockShopTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "category"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCategory", 
    "getIsOtgRewardsAvailable", 
    "getMaxCategory", 
    "getShopOnOpenState", 
    "getShowWelcomeScreen", 
    "getSpecialCurrencyCount", 
    "getYears", 
    "onOpenBtnClick", 
    "onShopBtnClick", 
    "setBonuses", 
    "setCategory", 
    "setIsOtgRewardsAvailable", 
    "setMaxCategory", 
    "setShopOnOpenState", 
    "setShowWelcomeScreen", 
    "setSpecialCurrencyCount", 
    "setYears"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getIsOtgRewardsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getMaxCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getShopOnOpenState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getShowWelcomeScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getSpecialCurrencyCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getYears

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setIsOtgRewardsAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setMaxCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setShopOnOpenState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setShowWelcomeScreen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setSpecialCurrencyCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setYears

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_reward_award_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ShopOnOpenState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AVAILABLE", 
    "DISABLED", 
    "NOT_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.WDR_CURRENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.WindowLayer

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view._AT_NICKNAME_BADGE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.unicode"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view._BT_NICKNAME_BADGE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.unicode"
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view._keySortOrder

- Kind: function
- Signature: (bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view._logger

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.collectSeniorityAwardViewClass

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.getPlayerSeniorityAwardsUrl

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.getRewardCategoryForUI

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.getRewardTooltipContent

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.getSeniorityAwardsBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "rewards", 
      "excluded", 
      "sortKey"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/rewards_helper.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.getVehicleCD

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.isWelcomeScreenNeeded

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.markWelcomeScreenShown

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

### gui.impl.lobby.seniority_awards.seniority_reward_award_view.showShop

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

- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.BlueprintScreenTooltips — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.LobbyNotificationWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityAwardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getIsOtgRewardsAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getMaxCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getShowWelcomeScreen (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getSpecialCurrencyCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.getYears (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setIsOtgRewardsAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setMaxCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setShowWelcomeScreen (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setSpecialCurrencyCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel.setYears (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onOpenBtnClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onShopBtnClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setSpecialCurrency (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__updateBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getExtraBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._getShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView._needBlockShopTransition (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ShopOnOpenState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_reward_award_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:16Z | runtime_introspection | Read-only REPL inventory: 225 symbols and 214 relationships.
