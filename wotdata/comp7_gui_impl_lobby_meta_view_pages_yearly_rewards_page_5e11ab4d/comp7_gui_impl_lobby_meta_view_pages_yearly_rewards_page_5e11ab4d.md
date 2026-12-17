# comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page runtime API

- Module: comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:32Z
- Symbols: 348
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "AccountSettings", 
    "AdditionalRewardsTooltip", 
    "BannerState", 
    "CACHE_SYNC_REASON", 
    "CrewMembersTooltip", 
    "FifthRankTooltip", 
    "GUI_ITEM_TYPE", 
    "GUI_START_BEHAVIOR", 
    "GeneralRankTooltip", 
    "GuiSettingsBehavior", 
    "IComp7Controller", 
    "ICustomizationService", 
    "IItemsCache", 
    "ISettingsCore", 
    "MetaRootViews", 
    "PageSubModelPresenter", 
    "ProgressionItemBaseModel", 
    "R", 
    "Rank", 
    "RewardsState", 
    "SEASONS_NUMBERS_BY_NAME", 
    "SeasonName", 
    "SeasonPointModel", 
    "SeasonPointState", 
    "SeasonPointTooltip", 
    "SixthRankTooltip", 
    "Style3dTooltip", 
    "VehicleRolesTooltipView", 
    "YearState", 
    "YearlyRewardsCardModel", 
    "YearlyRewardsModel", 
    "YearlyRewardsPage", 
    "_DEFAULT_PREVIEW_VEHICLE", 
    "_SeasonPointsGenerator", 
    "absolute_import", 
    "args2params", 
    "backport", 
    "dependency", 
    "fillVehicleModel", 
    "findFirst", 
    "first", 
    "getPlayerDivision", 
    "getPlayerDivisionByRating", 
    "getProgressionYearState", 
    "getRankDivisions", 
    "getRankEnumValue", 
    "getSeasonNameEnum", 
    "getStylePreviewVehicle", 
    "hasAvailableOfferYearlyRewardGiftTokens", 
    "hasYearlyRewardToken", 
    "makeVehicleTypeCompDescrByName", 
    "packYearlyRewardMetaView", 
    "partial", 
    "seasonPointsCodeBySeasonNumber", 
    "setDivisionData", 
    "setElitePercentage", 
    "setRankData", 
    "showComp7MetaRootTab", 
    "showComp7StylePreview", 
    "showComp7YearlyRewardsSelectionWindow", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusModels", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "packedBonuses", 
      "showCount"
    ], 
    "code_flags": 79, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.BannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "NOTACCRUEDREWARDS", 
    "REWARDSRECEIVED", 
    "REWARDSSELECTIONAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FifthRankTooltip__comp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/fifth_rank_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GUI_START_BEHAVIOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GeneralRankTooltip__params", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/general_rank_tooltip.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GuiSettingsBehavior

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.MetaRootViews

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getDivisions", 
    "getDivisionsType", 
    "getFrom", 
    "getRank", 
    "getTo", 
    "setDivisions", 
    "setFrom", 
    "setRank", 
    "setTo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_base_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_base_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getDivisionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_base_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_base_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_base_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_base_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setDivisions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_base_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_base_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_base_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setTo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_base_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.RewardsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLAIMED", 
    "GUARANTEED", 
    "NOTAVAILABLE", 
    "POSSIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getSeason", 
    "getState", 
    "setSeason", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_point_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.getSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_point_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_point_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.setSeason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_point_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_point_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACHIEVED", 
    "NOTACHIEVED", 
    "POSSIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SeasonPointTooltip__comp7Controller", 
    "_SeasonPointTooltip__params", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/season_point_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/sixth_rank_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Style3dTooltip__c11nService", 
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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip._onLoading

- Kind: method
- Signature: (self, styleId, vehiclesStr, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "vehiclesStr"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/style3d_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleRolesTooltipView__itemsCache", 
    "_VehicleRolesTooltipView__rankedController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView._onLoading

- Kind: method
- Signature: (self, vehicleCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/vehicle_role_descr_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "FINISHED", 
    "NOTSTARTED", 
    "OFFSEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getRewards", 
    "getRewardsState", 
    "getRewardsType", 
    "getSeasonPoints", 
    "getSeasonPointsType", 
    "getVehicleType", 
    "setRewards", 
    "setRewardsState", 
    "setSeasonPoints", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_card_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_card_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewardsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_card_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_card_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_card_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getSeasonPointsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_card_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_card_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_card_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setRewardsState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_card_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setSeasonPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_card_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getBannerState", 
    "getCards", 
    "getCardsType", 
    "getCurrentRank", 
    "getHasDataError", 
    "getIsQualificationActive", 
    "getRanks", 
    "getRanksType", 
    "getTopPercentage", 
    "getWithIntro", 
    "onGoToRewardsSelection", 
    "onGoToStylePreview", 
    "onGoToVehiclePreview", 
    "onIntroViewed", 
    "setBannerState", 
    "setCards", 
    "setCurrentRank", 
    "setHasDataError", 
    "setIsQualificationActive", 
    "setRanks", 
    "setTopPercentage", 
    "setWithIntro"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getBannerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getHasDataError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getIsQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getRanksType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getTopPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getWithIntro

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setBannerState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setCards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setCurrentRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setHasDataError

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setIsQualificationActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setRanks

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setTopPercentage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setWithIntro

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_YearlyRewardsPage__areActualSeasonPointsReceived", 
    "_YearlyRewardsPage__bonusData", 
    "_YearlyRewardsPage__c11nService", 
    "_YearlyRewardsPage__comp7Controller", 
    "_YearlyRewardsPage__fillRewards", 
    "_YearlyRewardsPage__getRewardStateForCard", 
    "_YearlyRewardsPage__isYearlyAnimationSeen", 
    "_YearlyRewardsPage__itemsCache", 
    "_YearlyRewardsPage__onConfigChanged", 
    "_YearlyRewardsPage__onEntitlementsUpdated", 
    "_YearlyRewardsPage__onGoToRewardsSelection", 
    "_YearlyRewardsPage__onQualificationStateUpdated", 
    "_YearlyRewardsPage__onRankUpdated", 
    "_YearlyRewardsPage__onRanksConfigChanged", 
    "_YearlyRewardsPage__onRewardsConfigChanged", 
    "_YearlyRewardsPage__onSeasonPointsReloaded", 
    "_YearlyRewardsPage__onSeasonPointsUpdated", 
    "_YearlyRewardsPage__onStylePreviewOpen", 
    "_YearlyRewardsPage__onSyncCompleted", 
    "_YearlyRewardsPage__onVehiclePreviewOpen", 
    "_YearlyRewardsPage__setCardSeasonPoints", 
    "_YearlyRewardsPage__setCardVehicleData", 
    "_YearlyRewardsPage__setCards", 
    "_YearlyRewardsPage__setCommonData", 
    "_YearlyRewardsPage__setInitialAnimationViewed", 
    "_YearlyRewardsPage__setLegendData", 
    "_YearlyRewardsPage__setSeasonData", 
    "_YearlyRewardsPage__setYearlyAnimationSeen", 
    "_YearlyRewardsPage__settingsCore", 
    "_YearlyRewardsPage__showStylePreview", 
    "_YearlyRewardsPage__tooltips", 
    "_YearlyRewardsPage__updateAllData", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__areActualSeasonPointsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__fillRewards

- Kind: method
- Signature: (self, cardModel, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardModel", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__getRewardStateForCard

- Kind: method
- Signature: (self, cardSeasonPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cardSeasonPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__isYearlyAnimationSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onEntitlementsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onGoToRewardsSelection

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onQualificationStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRankUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRanksConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRewardsConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsReloaded

- Kind: method
- Signature: (self, isSuccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSuccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onStylePreviewOpen

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSyncCompleted

- Kind: method
- Signature: (self, reason, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onVehiclePreviewOpen

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCardSeasonPoints

- Kind: method
- Signature: (cardModel, cardSeasonPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cardModel", 
      "cardSeasonPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCardVehicleData

- Kind: method
- Signature: (self, model, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCards

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCommonData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setInitialAnimationViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setLegendData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setSeasonData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setYearlyAnimationSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__showStylePreview

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "styleBonus", 
      "cardIndex", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__updateAllData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.ranksConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._DEFAULT_PREVIEW_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SeasonPointsGenerator__comp7Controller", 
    "_SeasonPointsGenerator__composePointsStates", 
    "_SeasonPointsGenerator__getAchievedPoints", 
    "getNext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator._SeasonPointsGenerator__composePointsStates

- Kind: method
- Signature: (self, areActualSeasonPointsReceived)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areActualSeasonPointsReceived"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator._SeasonPointsGenerator__getAchievedPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator.getNext

- Kind: method
- Signature: (self, rewardsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_rewards_page.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "vehicleItem", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getPlayerDivision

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_shared.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getPlayerDivisionByRating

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getProgressionYearState

- Kind: function
- Signature: (modeController, yearStateClazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modeController", 
      "yearStateClazz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_shared.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getRankDivisions

- Kind: function
- Signature: (rank, ranksConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rank", 
      "ranksConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_view_helper.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getRankEnumValue

- Kind: function
- Signature: (division)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "division"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_shared.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getSeasonNameEnum

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "modeController", 
      "seasonNameClazz", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_model_helpers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.getStylePreviewVehicle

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.hasAvailableOfferYearlyRewardGiftTokens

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.hasYearlyRewardToken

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.makeVehicleTypeCompDescrByName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.packYearlyRewardMetaView

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.partial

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.seasonPointsCodeBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.setDivisionData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemModel", 
      "divisions", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_view_helper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.setElitePercentage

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

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.setRankData

- Kind: function
- Signature: (itemModel, rank, ranksConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemModel", 
      "rank", 
      "ranksConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_view_helper.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.showComp7MetaRootTab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tabId"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.showComp7StylePreview

- Kind: function
- Signature: (vehCD, style, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehCD", 
      "style"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.showComp7YearlyRewardsSelectionWindow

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
    "first_line": 145, 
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

- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.BannerState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.CrewMembersTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.FifthRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GeneralRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.GuiSettingsBehavior — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applySetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applySettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.applyStorages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.clearStorages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.confirmChanges (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.getApplyMethod (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.getSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.isSettingChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.packSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.previewSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.revertSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.interfaceScale (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.isReady (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.options (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.serverSettings (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore.storages (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.PageSubModelPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getDivisions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getDivisionsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.getTo (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setDivisions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel.setTo (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.ProgressionItemBaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Rank — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.RewardsState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.getSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.setSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SeasonPointTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.SixthRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.Style3dTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.VehicleRolesTooltipView — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewardsState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getSeasonPointsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.getVehicleType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setRewardsState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.setSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel.vehicle (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsCardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getBannerState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getCurrentRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getHasDataError (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getIsQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getRanks (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getRanksType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.getWithIntro (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setBannerState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setCards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setCurrentRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setHasDataError (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setIsQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setRanks (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel.setWithIntro (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__areActualSeasonPointsReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__fillRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__getRewardStateForCard (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__isYearlyAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onEntitlementsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onQualificationStateUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRankUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRanksConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onRewardsConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsReloaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onStylePreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__onVehiclePreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCardSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCardVehicleData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setCommonData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setInitialAnimationViewed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setLegendData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setSeasonData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__setYearlyAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__showStylePreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._YearlyRewardsPage__updateAllData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.YearlyRewardsPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator._SeasonPointsGenerator__composePointsStates (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator._SeasonPointsGenerator__getAchievedPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator.getNext (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page._SeasonPointsGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:32Z | runtime_introspection | Read-only REPL inventory: 348 symbols and 328 relationships.
