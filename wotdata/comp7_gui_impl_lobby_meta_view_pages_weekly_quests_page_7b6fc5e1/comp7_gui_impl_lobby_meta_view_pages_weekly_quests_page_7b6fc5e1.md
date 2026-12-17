# comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page runtime API

- Module: comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:31Z
- Symbols: 179
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "BackportTooltipWindow", 
    "BonusModel", 
    "COMP7_UI_SECTION", 
    "COMP7_WEEKLY_QUESTS_PAGE_TOKENS_COUNT", 
    "ChoiceRewardState", 
    "Comp7WeeklyQuestPacker", 
    "IComp7Controller", 
    "IComp7WeeklyQuestsController", 
    "MetaRootViews", 
    "PageSubModelPresenter", 
    "ProgressPointsModel", 
    "R", 
    "WeeklyQuestsPage", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "getComp7BonusPacker", 
    "isWeeklyRewardClaimable", 
    "isWeeklyRewardClaimed", 
    "logging", 
    "packQuestBonuses", 
    "packTokensRewardsQuestBonuses", 
    "showComp7WeeklyQuestsRewardsSelectionWindow", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings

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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsCompensation", 
    "getLabel", 
    "getName", 
    "getProbability", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "setIndex", 
    "setIsCompensation", 
    "setLabel", 
    "setName", 
    "setProbability", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getIsCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setIsCompensation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setProbability

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.COMP7_UI_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.COMP7_WEEKLY_QUESTS_PAGE_TOKENS_COUNT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ChoiceRewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "CLAIMED", 
    "DEFAULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7WeeklyQuestPacker__comp7Controller", 
    "_Comp7WeeklyQuestPacker__getQuestState", 
    "_Comp7WeeklyQuestPacker__hasSuitableVehicles", 
    "_Comp7WeeklyQuestPacker__isComp7Available", 
    "_Comp7WeeklyQuestPacker__isUnavailablePeriod", 
    "getData", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker.getData

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker.pack

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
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
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pageId"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getRewards", 
    "getRewardsType", 
    "setCount", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progress_points_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progress_points_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progress_points_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progress_points_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progress_points_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progress_points_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_WeeklyQuestsPage__comp7Controller", 
    "_WeeklyQuestsPage__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestsPage__getClaimWeeklyRewardButtonState", 
    "_WeeklyQuestsPage__onAnimationEnd", 
    "_WeeklyQuestsPage__onGoToRewardsSelection", 
    "_WeeklyQuestsPage__onWeeklyQuestsUpdated", 
    "_WeeklyQuestsPage__setProgressAnimationToBeShown", 
    "_WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast", 
    "_WeeklyQuestsPage__tooltipDataById", 
    "_WeeklyQuestsPage__updateData", 
    "_WeeklyQuestsPage__updateProgressPointModels", 
    "_WeeklyQuestsPage__updateQuestCardModels", 
    "_WeeklyQuestsPage__updateRewardsInTooltips", 
    "_getEvents", 
    "createToolTip", 
    "finalize", 
    "initialize", 
    "pageId", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__getClaimWeeklyRewardButtonState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onGoToRewardsSelection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onWeeklyQuestsUpdated

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__setProgressAnimationToBeShown

- Kind: method
- Signature: (model, numCompletedBattleQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "numCompletedBattleQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast

- Kind: method
- Signature: (weeklyQuests, questsPerWeek)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "weeklyQuests", 
      "questsPerWeek"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateData

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateProgressPointModels

- Kind: method
- Signature: (self, tokenQuests, numBattleQuestsToCompleteByTokenQuestIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenQuests", 
      "numBattleQuestsToCompleteByTokenQuestIdx"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateQuestCardModels

- Kind: method
- Signature: (self, sortedBattleQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sortedBattleQuests"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateRewardsInTooltips

- Kind: method
- Signature: (self, qID, packedBonuses, tooltipsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "qID", 
      "packedBonuses", 
      "tooltipsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/weekly_quests_page.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page._logger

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

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.getComp7BonusPacker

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.isWeeklyRewardClaimable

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_quest_helpers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.isWeeklyRewardClaimed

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_quest_helpers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.packQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonuses", 
      "bonusPacker", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.packTokensRewardsQuestBonuses

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.showComp7WeeklyQuestsRewardsSelectionWindow

- Kind: function
- Signature: (category=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 153, 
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

- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getIsCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getProbability (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getTooltipContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getTooltipId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setIsCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setProbability (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setTooltipContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setTooltipId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel.setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ChoiceRewardState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker.getData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.Comp7WeeklyQuestPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.IComp7WeeklyQuestsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.PageSubModelPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.getRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.setCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel.setRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.ProgressPointsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__getClaimWeeklyRewardButtonState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onAnimationEnd (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__onWeeklyQuestsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__setProgressAnimationToBeShown (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateProgressPointModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateQuestCardModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._WeeklyQuestsPage__updateRewardsInTooltips (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page.WeeklyQuestsPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:31Z | runtime_introspection | Read-only REPL inventory: 179 symbols and 173 relationships.
