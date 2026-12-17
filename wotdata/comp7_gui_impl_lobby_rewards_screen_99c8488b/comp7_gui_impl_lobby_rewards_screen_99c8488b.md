# comp7.gui.impl.lobby.rewards_screen runtime API

- Module: comp7.gui.impl.lobby.rewards_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:39Z
- Symbols: 390
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.rewards_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "AccountSettings", 
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "COMP7_LAST_MASKOT_WITH_SEEN_REWARD", 
    "COMP7_LAST_SEASON_WITH_SEEN_REWARD", 
    "COMP7_MASKOT_ID", 
    "Comp7SelectableRewardManager", 
    "IComp7Controller", 
    "IComp7ShopController", 
    "IHangarSpaceSwitchController", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "LobbyNotificationWindow", 
    "MetaRootViews", 
    "QualificationRewardsView", 
    "QualificationRewardsWindow", 
    "R", 
    "RanksRewardsView", 
    "RanksRewardsWindow", 
    "RewardsScreenModel", 
    "SELECTABLE_BONUS_NAME", 
    "SeasonName", 
    "SeasonResult", 
    "SelectedRewardsView", 
    "SelectedRewardsWindow", 
    "ShopControllerStatus", 
    "ShopInfoType", 
    "SoundGroups", 
    "TOOLTIPS_CONSTANTS", 
    "TokensRewardsView", 
    "TokensRewardsWindow", 
    "TooltipData", 
    "Type", 
    "VehicleRolesTooltipView", 
    "VehicleVideoSounds", 
    "VehiclesBonus", 
    "VideoState", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowLayer", 
    "Windowing", 
    "YearlyRewardsView", 
    "YearlyRewardsWindow", 
    "_BaseRewardsView", 
    "_BonusData", 
    "_MAIN_REWARDS", 
    "_MAX_MAIN_REWARDS_COUNT", 
    "_QuestRewardsView", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "comp7_prb_helpers", 
    "comp7_qualification_helpers", 
    "comp7_shared", 
    "copy", 
    "dependency", 
    "event_dispatcher", 
    "fillIntsArray", 
    "fillVehicleModel", 
    "fillViewModelsArray", 
    "findFirst", 
    "first", 
    "getPeriodicQuestsByDivision", 
    "getSeasonNameEnum", 
    "getYearlyRewardsRank", 
    "logging", 
    "namedtuple", 
    "packQualificationRewardsQuestBonuses", 
    "packRanksRewardsQuestBonuses", 
    "packSelectedRewardsBonuses", 
    "packTokensRewardsQuestBonuses", 
    "packYearlyRewardVehicleBonuses", 
    "packYearlyRewardsBonuses", 
    "parseComp7RanksQuestID", 
    "seasonPointsCodeBySeasonNumber", 
    "shared_events", 
    "switchVideoOverlaySoundFilter", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.AccountSettings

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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AccountSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip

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

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip", 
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

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip", 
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

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip", 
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

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip", 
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

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip", 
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

### comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip"
}

### comp7.gui.impl.lobby.rewards_screen.BackportTooltipWindow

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

### comp7.gui.impl.lobby.rewards_screen.COMP7_LAST_MASKOT_WITH_SEEN_REWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.rewards_screen.COMP7_LAST_SEASON_WITH_SEEN_REWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.rewards_screen.COMP7_MASKOT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7SelectableRewardManager__getTokenGiftCount", 
    "_FEATURE", 
    "_offersDataProvider", 
    "getBonusOfferToken", 
    "getGiftCount", 
    "getGiftCountPerToken", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount

- Kind: method
- Signature: (cls, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "token", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getBonusOfferToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getGiftCount

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getGiftCountPerToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller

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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7Controller", 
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

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.buyProduct

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "productCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.hasNewDiscounts

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newRank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.hasNewProducts

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.isShopEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController"
}

### comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.validateCachedProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IComp7ShopController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IItemsCache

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

### comp7.gui.impl.lobby.rewards_screen.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IItemsCache"
}

### comp7.gui.impl.lobby.rewards_screen.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IItemsCache", 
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

### comp7.gui.impl.lobby.rewards_screen.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IItemsCache", 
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

### comp7.gui.impl.lobby.rewards_screen.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IItemsCache"
}

### comp7.gui.impl.lobby.rewards_screen.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IItemsCache", 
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

### comp7.gui.impl.lobby.rewards_screen.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IItemsCache", 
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

### comp7.gui.impl.lobby.rewards_screen.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IItemsCache"
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider"
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow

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

### comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow", 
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

### comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow", 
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

### comp7.gui.impl.lobby.rewards_screen.MetaRootViews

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

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_QualificationRewardsView__divisions", 
    "_QualificationRewardsView__getDivisions", 
    "_QualificationRewardsView__getRanks", 
    "_QualificationRewardsView__hasShopProduct", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "_setProductsData"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__getDivisions

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__getRanks

- Kind: method
- Signature: (self, divisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "divisions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__hasShopProduct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._packBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._setProductsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.QualificationRewardsWindow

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

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_RanksRewardsView__comp7Controller", 
    "_RanksRewardsView__division", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getType", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "_setProductsData"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RanksRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RanksRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RanksRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._packBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RanksRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._setProductsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RanksRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RanksRewardsWindow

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

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_initialize", 
    "getAdditionalRewards", 
    "getAdditionalRewardsType", 
    "getDivision", 
    "getHasNextScreen", 
    "getHasRankInactivity", 
    "getHasYearlyVehicle", 
    "getMainRewards", 
    "getMainRewardsType", 
    "getQualificationBattles", 
    "getQualificationBattlesType", 
    "getRank", 
    "getRankList", 
    "getRankListType", 
    "getSeasonName", 
    "getSeasonsResults", 
    "getSeasonsResultsType", 
    "getShopInfoType", 
    "getShowSeasonResults", 
    "getTokensCount", 
    "getType", 
    "getVehicleType", 
    "getVideoState", 
    "onChangeType", 
    "onClose", 
    "onOpenNextScreen", 
    "onOpenShop", 
    "onVideoStateChange", 
    "setAdditionalRewards", 
    "setDivision", 
    "setHasNextScreen", 
    "setHasRankInactivity", 
    "setHasYearlyVehicle", 
    "setMainRewards", 
    "setQualificationBattles", 
    "setRank", 
    "setRankList", 
    "setSeasonName", 
    "setSeasonsResults", 
    "setShopInfoType", 
    "setShowSeasonResults", 
    "setTokensCount", 
    "setType", 
    "setVideoState", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getAdditionalRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getAdditionalRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasNextScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasRankInactivity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasYearlyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getMainRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getMainRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getQualificationBattlesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRankList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRankListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonsResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonsResultsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getShopInfoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getShowSeasonResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getVideoState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setAdditionalRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setDivision

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasNextScreen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasRankInactivity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasYearlyVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setMainRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setQualificationBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setRankList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setSeasonName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setSeasonsResults

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setShopInfoType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setShowSeasonResults

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setTokensCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setVideoState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_screen_model.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel"
}

### comp7.gui.impl.lobby.rewards_screen.SELECTABLE_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.rewards_screen.SeasonName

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

### comp7.gui.impl.lobby.rewards_screen.SeasonResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getRank", 
    "getSeasonName", 
    "getSeasonPointsCount", 
    "setRank", 
    "setSeasonName", 
    "setSeasonPointsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.SeasonResult._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_result.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_result.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.getSeasonName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_result.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.getSeasonPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_result.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_result.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.setSeasonName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_result.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.SeasonResult.setSeasonPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SeasonResult", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/season_result.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getMainRewardsCount", 
    "_onLoading", 
    "_packBonuses"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView._getMainRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView._packBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.SelectedRewardsWindow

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

### comp7.gui.impl.lobby.rewards_screen.ShopControllerStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DATA_READY", 
    "ERROR", 
    "IDLE", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.ShopInfoType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISCOUNT", 
    "NONE", 
    "OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.TOOLTIPS_CONSTANTS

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

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_TokensRewardsView__isSelectableReward", 
    "_TokensRewardsView__onOpenNextScreen", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "_setProductsData", 
    "willOpenRewardsSelection"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._TokensRewardsView__isSelectableReward

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._TokensRewardsView__onOpenNextScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._getMainRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._packBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._setProductsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsView.willOpenRewardsSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.TokensRewardsWindow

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

### comp7.gui.impl.lobby.rewards_screen.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TooltipData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TooltipData"
}

### comp7.gui.impl.lobby.rewards_screen.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TooltipData"
}

### comp7.gui.impl.lobby.rewards_screen.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TooltipData"
}

### comp7.gui.impl.lobby.rewards_screen.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TooltipData"
}

### comp7.gui.impl.lobby.rewards_screen.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.TooltipData"
}

### comp7.gui.impl.lobby.rewards_screen.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DIVISION", 
    "QUALIFICATIONRANK", 
    "QUALIFICATIONREWARDS", 
    "RANK", 
    "RANKREWARDS", 
    "SELECTEDREWARDS", 
    "TOKENSREWARDS", 
    "YEARLYREWARDS", 
    "YEARLYVEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView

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

### comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView._onLoading

- Kind: method
- Signature: (self, vehicleCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView", 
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

### comp7.gui.impl.lobby.rewards_screen.VehicleVideoSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "END", 
    "PAUSE", 
    "RESUME", 
    "START"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehInfo", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehicleInfo", 
      "iconGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.VideoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ENDED", 
    "NOTSTARTED", 
    "PAUSED", 
    "RESUMED", 
    "STARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.ViewImpl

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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewImpl", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewSettings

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

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings", 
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

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.ViewSettings"
}

### comp7.gui.impl.lobby.rewards_screen.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.WindowLayer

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

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_YearlyRewardsView__bonuses", 
    "_YearlyRewardsView__comp7Controller", 
    "_YearlyRewardsView__hasOfferReward", 
    "_YearlyRewardsView__hasYearlyVehicle", 
    "_YearlyRewardsView__itemsCache", 
    "_YearlyRewardsView__offersDataProvider", 
    "_YearlyRewardsView__onChangeType", 
    "_YearlyRewardsView__onOffersUpdated", 
    "_YearlyRewardsView__onOpenNextScreen", 
    "_YearlyRewardsView__onVideoStateChange", 
    "_YearlyRewardsView__onWindowAccessibilityChanged", 
    "_YearlyRewardsView__updateSeasonsResults", 
    "_YearlyRewardsView__updateYearlyVehicle", 
    "_YearlyRewardsView__willOpenRewardsSelection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "createToolTip", 
    "willOpenRewardsSelection"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onChangeType

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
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

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onOffersUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onOpenNextScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onVideoStateChange

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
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

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onWindowAccessibilityChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__updateSeasonsResults

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__updateYearlyVehicle

- Kind: method
- Signature: (self, model, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._getMainRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._packBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView.willOpenRewardsSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.YearlyRewardsWindow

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

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bonusData", 
    "_finalize", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonusData", 
    "_packBonuses", 
    "_setRewards", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._getMainRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._packBonusData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._packBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._setRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
}

### comp7.gui.impl.lobby.rewards_screen._BonusData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_BonusData(bonus, tooltip)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonus", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.impl.lobby.rewards_screen._BonusData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BonusData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._BonusData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _BonusData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BonusData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._BonusData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _BonusData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BonusData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen._BonusData.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BonusData"
}

### comp7.gui.impl.lobby.rewards_screen._BonusData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._BonusData"
}

### comp7.gui.impl.lobby.rewards_screen._MAX_MAIN_REWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_QuestRewardsView__goToShop", 
    "_QuestRewardsView__onOpenShop", 
    "_QuestRewardsView__onShopStatusUpdated", 
    "_QuestRewardsView__onSpaceUpdated", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_comp7Controller", 
    "_comp7ShopController", 
    "_getEvents", 
    "_onLoading", 
    "_setProductsData", 
    "_spaceSwitchController"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
  ]
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__goToShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onOpenShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onShopStatusUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onSpaceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._setProductsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen._logger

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

### comp7.gui.impl.lobby.rewards_screen.args2params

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

### comp7.gui.impl.lobby.rewards_screen.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.fillIntsArray

- Kind: function
- Signature: (numbers, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "numbers", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.fillVehicleModel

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

### comp7.gui.impl.lobby.rewards_screen.fillViewModelsArray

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

### comp7.gui.impl.lobby.rewards_screen.findFirst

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

### comp7.gui.impl.lobby.rewards_screen.first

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

### comp7.gui.impl.lobby.rewards_screen.getPeriodicQuestsByDivision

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

### comp7.gui.impl.lobby.rewards_screen.getSeasonNameEnum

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

### comp7.gui.impl.lobby.rewards_screen.getYearlyRewardsRank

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

### comp7.gui.impl.lobby.rewards_screen.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_screen.packQualificationRewardsQuestBonuses

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.packRanksRewardsQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "quest", 
      "periodicQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.packSelectedRewardsBonuses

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
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.packTokensRewardsQuestBonuses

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

### comp7.gui.impl.lobby.rewards_screen.packYearlyRewardVehicleBonuses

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
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.packYearlyRewardsBonuses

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
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_screen.parseComp7RanksQuestID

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

### comp7.gui.impl.lobby.rewards_screen.seasonPointsCodeBySeasonNumber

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

### comp7.gui.impl.lobby.rewards_screen.switchVideoOverlaySoundFilter

- Kind: function
- Signature: (on=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "on"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/sounds/filters.py", 
    "first_line": 63, 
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

- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getBonusOfferToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getGiftCountPerToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.Comp7SelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IComp7ShopController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getOffer (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.init (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.start (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.update (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider.isSynced (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow._getParent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow.load (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.LobbyNotificationWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__getDivisions (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__getRanks (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._QualificationRewardsView__hasShopProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView._setProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsView — INHERITS → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.QualificationRewardsWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._getType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RanksRewardsView._setProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsView — INHERITS → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.RanksRewardsWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getAdditionalRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getAdditionalRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasNextScreen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getHasYearlyVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getMainRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getMainRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getQualificationBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getQualificationBattlesType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRankList (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getRankListType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonsResults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getSeasonsResultsType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getShopInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getShowSeasonResults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getTokensCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getVehicleType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.getVideoState (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setAdditionalRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasNextScreen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setHasYearlyVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setMainRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setQualificationBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setRankList (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setSeasonsResults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setShopInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setShowSeasonResults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setTokensCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.setVideoState (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel.vehicle (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.RewardsScreenModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.SeasonResult._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.SeasonResult.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.SeasonResult.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.SeasonResult.getSeasonPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.SeasonResult.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.SeasonResult.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.SeasonResult.setSeasonPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SeasonResult — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.SelectedRewardsView — INHERITS → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.SelectedRewardsWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ShopControllerStatus — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ShopInfoType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._TokensRewardsView__isSelectableReward (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._TokensRewardsView__onOpenNextScreen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TokensRewardsView._setProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TokensRewardsView.willOpenRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsView — INHERITS → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.TokensRewardsWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.TooltipData — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TooltipData._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TooltipData — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TooltipData._make (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TooltipData — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.TooltipData._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.TooltipData.isSpecial (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.TooltipData.isWulfTooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.TooltipData.specialAlias (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.TooltipData.specialArgs (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.TooltipData.tooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.Type — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.VehicleRolesTooltipView — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.VehicleVideoSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.compensation (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.format (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.formatValue (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.formattedList (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getIconLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentCycle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentDays (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getRentWins (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.VideoState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onChangeType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onOffersUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onOpenNextScreen (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onVideoStateChange (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__onWindowAccessibilityChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__updateSeasonsResults (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._YearlyRewardsView__updateYearlyVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView.willOpenRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsView — INHERITS → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen.YearlyRewardsWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._packBonusData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView._setRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen._BaseRewardsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen._BonusData — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BonusData._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BonusData — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BonusData._make (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BonusData — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._BonusData._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._BonusData — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen._BonusData.bonus (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen._BonusData — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_screen._BonusData.tooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_screen._BonusData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__goToShop (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onOpenShop (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onShopStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._QuestRewardsView__onSpaceUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView._setProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_screen._QuestRewardsView — INHERITS → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_screen — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.rewards_screen — IMPORTS → SoundGroups (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen — IMPORTS → Windowing (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen — IMPORTS → comp7.gui.prb_control.entities.comp7_prb_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen — IMPORTS → comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_screen — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:39Z | runtime_introspection | Read-only REPL inventory: 390 symbols and 378 relationships.
