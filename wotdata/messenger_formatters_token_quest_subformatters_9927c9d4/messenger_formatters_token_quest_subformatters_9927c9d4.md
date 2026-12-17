# messenger.formatters.token_quest_subformatters runtime API

- Module: messenger.formatters.token_quest_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:12Z
- Symbols: 627
- Resources: 0

## Runtime symbols

### messenger.formatters.token_quest_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 89, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "AccountSettings", 
    "AsyncTokenQuestsSubFormatter", 
    "BADGES_BLOCK", 
    "BattleMattersAwardsFormatter", 
    "BattleMattersAwardsFormatterBase", 
    "BattleMattersClientAwardsFormatter", 
    "BattleMattersQuestAchievesFormatter", 
    "BattlePassAutoSelectRewardsFormatter", 
    "BattlePassDefaultAwardsFormatter", 
    "BattlePassQuestAchievesFormatter", 
    "CollectionsFormatter", 
    "CrewPerksFormatter", 
    "Currency", 
    "DB_ID_TO_RECORD", 
    "EOL", 
    "IBattleMattersController", 
    "ICollectionsSystemController", 
    "IEventsCache", 
    "ILobbyContext", 
    "IRankedBattlesController", 
    "ISeniorityAwardsController", 
    "ISystemMessages", 
    "ITokenQuestsSubFormatter", 
    "IWinbackController", 
    "IWotPlusController", 
    "InvoiceReceivedFormatter", 
    "LootBoxTokenQuestFormatter", 
    "MessageData", 
    "NotificationPriorityLevel", 
    "QuestAchievesFormatter", 
    "R", 
    "RANKEDBATTLES_CONSTS", 
    "RANKED_YEAR_POSITION", 
    "RECORD_DB_IDS", 
    "RankedDossierKeys", 
    "RankedFinalTokenQuestFormatter", 
    "RankedQuestAchievesFormatter", 
    "RankedSeasonTokenQuestFormatter", 
    "RankedTokenQuestFormatter", 
    "RankedYearLeaderFormatter", 
    "RecruitQuestsFormatter", 
    "SYS_MESSAGE_TYPE", 
    "SeniorityAwardsFormatter", 
    "SeniorityAwardsQuestAchievesFormatter", 
    "SeniorityAwardsVehicleSelectedFormatter", 
    "ServiceChannelFormatter", 
    "ServiceChannelMessage", 
    "SkipNotificationFormatter", 
    "SteamCompletionFormatter", 
    "SyncTokenQuestsSubFormatter", 
    "TOP_LEAGUE_ID", 
    "TimeFormatter", 
    "TokenQuestsSubFormatter", 
    "UNDEFINED_LEAGUE_ID", 
    "WaitItemsSyncFormatter", 
    "WinbackClientRewardFormatter", 
    "WinbackQuestAchievesFormatter", 
    "WinbackRewardFormatter", 
    "WinbackRewardFormatterBase", 
    "WotPlusAttendanceRewardsFormatter", 
    "WotPlusAttendanceRewardsFormatterTestSMViewer", 
    "YEAR_POINTS_TOKEN", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "chain", 
    "constants", 
    "dependency", 
    "first", 
    "g_settings", 
    "getBonuses", 
    "getCustomizationItemData", 
    "getIdxFromQuestID", 
    "getMergedBonusesFromDicts", 
    "getRewardsForQuests", 
    "getSourceIdFromQuest", 
    "isACEmailConfirmationQuest", 
    "logging", 
    "popCollectionEntitlements", 
    "range", 
    "ranked_helpers", 
    "re", 
    "text_styles", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

### messenger.formatters.token_quest_subformatters.ACHIEVEMENT_BLOCK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### messenger.formatters.token_quest_subformatters.AccountSettings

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

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings", 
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

### messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.BADGES_BLOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter", 
    "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase"
  ]
}

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter", 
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

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleMattersAwardsFormatterBase__AWARD_TYPE", 
    "_BattleMattersAwardsFormatterBase__MESSAGE_TEMPLATE", 
    "_BattleMattersAwardsFormatterBase__TOKEN_TYPE", 
    "_BattleMattersAwardsFormatterBase__battleMattersController", 
    "_BattleMattersAwardsFormatterBase__buildMessage", 
    "_format", 
    "_isQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._BattleMattersAwardsFormatterBase__buildMessage

- Kind: method
- Signature: (self, questID, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase"
  ]
}

### messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattleMattersQuestAchievesFormatter__battleMattersController", 
    "_processTokens", 
    "isWithSelectableReward"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter.isWithSelectableReward

- Kind: method
- Signature: (cls, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "awardsDict"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassAutoSelectRewardsFormatter__BATTLE_PASS_AUTOSELECT_TOKEN_QUEST_PREFIX", 
    "_BattlePassAutoSelectRewardsFormatter__MESSAGE_TEMPLATE", 
    "_BattlePassAutoSelectRewardsFormatter__buildMessage", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter._BattlePassAutoSelectRewardsFormatter__buildMessage

- Kind: method
- Signature: (self, questIDs, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questIDs", 
      "message"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter", 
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

### messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattlePassDefaultAwardsFormatter__BATTLE_PASS_TOKEN_QUEST_PATTERN", 
    "_BattlePassDefaultAwardsFormatter__COLLECTION_ITEMS_TEMPLATE", 
    "_BattlePassDefaultAwardsFormatter__MESSAGE_TEMPLATE", 
    "_BattlePassDefaultAwardsFormatter__buildMessage", 
    "_BattlePassDefaultAwardsFormatter__collectionsSystem", 
    "_BattlePassDefaultAwardsFormatter__makeCollectionMessage", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._BattlePassDefaultAwardsFormatter__buildMessage

- Kind: method
- Signature: (self, questID, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._BattlePassDefaultAwardsFormatter__makeCollectionMessage

- Kind: method
- Signature: (self, entitlements, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entitlements", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter", 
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

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BULLET", 
    "_BattlePassQuestAchievesFormatter__getFormattedStyleProgress", 
    "_BattlePassQuestAchievesFormatter__offersProvider", 
    "_BattlePassQuestAchievesFormatter__processLootBoxTokens", 
    "_BattlePassQuestAchievesFormatter__processRewardChoiceTokens", 
    "_BattlePassQuestAchievesFormatter__processStyleTokens", 
    "_extractAchievements", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__getFormattedStyleProgress

- Kind: method
- Signature: (cls, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "token"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processLootBoxTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokens"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processRewardChoiceTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokens"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processStyleTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokens"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "count"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.CollectionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_CollectionsFormatter__BULLET", 
    "_CollectionsFormatter__formatItems", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.CollectionsFormatter._CollectionsFormatter__formatItems

- Kind: method
- Signature: (cls, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.CollectionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "items"
    ], 
    "code_flags": 147459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.CollectionsFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.CollectionsFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.CrewPerksFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CrewPerksFormatter__MESSAGE_TEMPLATE", 
    "_CrewPerksFormatter__QUEST_PREFIX", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.CrewPerksFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.CrewPerksFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.CrewPerksFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.CrewPerksFormatter", 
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

### messenger.formatters.token_quest_subformatters.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.formatters.token_quest_subformatters.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.formatters.token_quest_subformatters.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.EOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reverseSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "requiredCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IEventsCache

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

### messenger.formatters.token_quest_subformatters.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache", 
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

### messenger.formatters.token_quest_subformatters.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext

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

### messenger.formatters.token_quest_subformatters.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext", 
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

### messenger.formatters.token_quest_subformatters.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController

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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController", 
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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController", 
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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController", 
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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController", 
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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController", 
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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController", 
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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController", 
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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController", 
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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController", 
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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController", 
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

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.token_quest_subformatters.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages"
}

### messenger.formatters.token_quest_subformatters.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.formatters.token_quest_subformatters.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDossierPopUps", 
    "_isQuestOfThisGroup", 
    "getPopUps", 
    "getQuestOfThisGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter._getDossierPopUps

- Kind: method
- Signature: (self, dossierData, popUpRecords)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierData", 
      "popUpRecords"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter.getQuestOfThisGroup

- Kind: method
- Signature: (cls, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### messenger.formatters.token_quest_subformatters.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "_InvoiceReceivedFormatter__DESTROY_PAIR_MODIFICATIONS_MSG_TEMPLATE", 
    "_InvoiceReceivedFormatter__INVALID_TYPE_ASSET", 
    "_InvoiceReceivedFormatter__assetHandlers", 
    "_InvoiceReceivedFormatter__auxMessagesHandlers", 
    "_InvoiceReceivedFormatter__blueprintsTemplateKeys", 
    "_InvoiceReceivedFormatter__currencyToInvoiceAsset", 
    "_InvoiceReceivedFormatter__eventsCache", 
    "_InvoiceReceivedFormatter__formatBlueprintsString", 
    "_InvoiceReceivedFormatter__getBerthsString", 
    "_InvoiceReceivedFormatter__getBlueprintContext", 
    "_InvoiceReceivedFormatter__getDiscardPairModificationsMsg", 
    "_InvoiceReceivedFormatter__getDossierString", 
    "_InvoiceReceivedFormatter__getEntitlementsString", 
    "_InvoiceReceivedFormatter__getFinOperationString", 
    "_InvoiceReceivedFormatter__getItemsString", 
    "_InvoiceReceivedFormatter__getL10nDescription", 
    "_InvoiceReceivedFormatter__getLootBoxString", 
    "_InvoiceReceivedFormatter__getMetaUrlData", 
    "_InvoiceReceivedFormatter__getPlatformCurrenciesString", 
    "_InvoiceReceivedFormatter__getPrestigePointsString", 
    "_InvoiceReceivedFormatter__getRankedBonusBattlesString", 
    "_InvoiceReceivedFormatter__getSlotsString", 
    "_InvoiceReceivedFormatter__getTankPremiumString", 
    "_InvoiceReceivedFormatter__getTankmenFreeXPString", 
    "_InvoiceReceivedFormatter__getTokensString", 
    "_InvoiceReceivedFormatter__getVehicleInfo", 
    "_InvoiceReceivedFormatter__getVehicleName", 
    "_InvoiceReceivedFormatter__goodiesCache", 
    "_InvoiceReceivedFormatter__messageTemplateKeys", 
    "_InvoiceReceivedFormatter__operationTemplateKeys", 
    "_InvoiceReceivedFormatter__prerocessRareAchievements", 
    "_InvoiceReceivedFormatter__processRentVehicleData", 
    "_InvoiceReceivedFormatter__purchaseCache", 
    "_InvoiceReceivedFormatter__waitForSyncData", 
    "_composeOperations", 
    "_formatAmount", 
    "_formatData", 
    "_formatPurchase", 
    "_getCompensationString", 
    "_getCustomizationCompensationString", 
    "_getMessageTemplateKey", 
    "_getOperationTimeString", 
    "_getVehicleNames", 
    "_processCompensations", 
    "canBeEmpty", 
    "format", 
    "getBlueprintString", 
    "getCustomizationCompensationString", 
    "getEnhancementsString", 
    "getEntitlementsString", 
    "getGoodiesString", 
    "getInvoiceDataAuxMessages", 
    "getRankedBonusBattlesString", 
    "getTankmenString", 
    "getVehiclesCompensationString", 
    "getVehiclesString"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__formatBlueprintsString

- Kind: method
- Signature: (cls, fragmentType, count, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "fragmentType", 
      "count", 
      "ctx"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBerthsString

- Kind: method
- Signature: (cls, berths)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "berths"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBlueprintContext

- Kind: method
- Signature: (cls, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "count"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDiscardPairModificationsMsg

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDossierString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getEntitlementsString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getFinOperationString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "assetType", 
      "amount", 
      "formatter"
    ], 
    "code_flags": 147523, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getItemsString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "installed"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getL10nDescription

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getLootBoxString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getMetaUrlData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPlatformCurrenciesString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPrestigePointsString

- Kind: method
- Signature: (cls, prestigePoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prestigePoints"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getRankedBonusBattlesString

- Kind: method
- Signature: (self, persistentBattles, dailyBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "persistentBattles", 
      "dailyBattles"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getSlotsString

- Kind: method
- Signature: (cls, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "slots"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankPremiumString

- Kind: method
- Signature: (cls, expireTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "expireTime"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankmenFreeXPString

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTokensString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleInfo

- Kind: method
- Signature: (cls, vehData, isWithdrawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehData", 
      "isWithdrawn"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleName

- Kind: method
- Signature: (cls, vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehCompDescr"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__prerocessRareAchievements

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__processRentVehicleData

- Kind: method
- Signature: (rentData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rentData"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 3202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__waitForSyncData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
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

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._composeOperations

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatAmount

- Kind: method
- Signature: (self, assetType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "assetType", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatData

- Kind: method
- Signature: (self, assetType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "assetType", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatPurchase

- Kind: method
- Signature: (self, assetType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "assetType", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getCompensationString

- Kind: method
- Signature: (cls, compensationMoney, strItemNames, htmlTplPostfix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "compensationMoney", 
      "strItemNames", 
      "htmlTplPostfix"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getCustomizationCompensationString

- Kind: method
- Signature: (cls, compensationMoney, strItemType, strItemName, amount, htmlTplPostfix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "compensationMoney", 
      "strItemType", 
      "strItemName", 
      "amount", 
      "htmlTplPostfix"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getMessageTemplateKey

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getOperationTimeString

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getVehicleNames

- Kind: method
- Signature: (cls, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicles"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._processCompensations

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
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

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getBlueprintString

- Kind: method
- Signature: (cls, blueprints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blueprints"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getCustomizationCompensationString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "customizationItem", 
      "htmlTplPostfix"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "InvoiceReceived"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getEnhancementsString

- Kind: method
- Signature: (cls, enhancements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "enhancements"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getEntitlementsString

- Kind: method
- Signature: (entitlements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entitlements"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getGoodiesString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "goodies", 
      "exclude"
    ], 
    "code_flags": 147523, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getInvoiceDataAuxMessages

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getRankedBonusBattlesString

- Kind: method
- Signature: (persistentBattles, dailyBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "persistentBattles", 
      "dailyBattles"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getTankmenString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tmen", 
      "dismiss"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getVehiclesCompensationString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicles", 
      "htmlTplPostfix"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "InvoiceReceived"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getVehiclesString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicles", 
      "htmlTplPostfix"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "InvoiceReceived"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 2203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LootBoxTokenQuestFormatter__TEMPLATE_NAME", 
    "_LootBoxTokenQuestFormatter__getInvoiceFormatMessage", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter._LootBoxTokenQuestFormatter__getInvoiceFormatMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter", 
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

### messenger.formatters.token_quest_subformatters.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.formatters.token_quest_subformatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData", 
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

### messenger.formatters.token_quest_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData", 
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

### messenger.formatters.token_quest_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData", 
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

### messenger.formatters.token_quest_subformatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData"
}

### messenger.formatters.token_quest_subformatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData"
}

### messenger.formatters.token_quest_subformatters.NotificationPriorityLevel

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

### messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.NotificationPriorityLevel", 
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

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 147531, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dogTags"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "count"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RANKEDBATTLES_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.token_quest_subformatters.RANKED_YEAR_POSITION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.token_quest_subformatters.RankedDossierKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ARCHIVE", 
    "SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RankedFinalTokenQuestFormatter__HTML_COMPENSATION_TEMPLATE", 
    "_RankedFinalTokenQuestFormatter__HTML_POINTS_TEMPLATE", 
    "_RankedFinalTokenQuestFormatter__MESSAGE_TEMPLATE_NAME", 
    "_RankedFinalTokenQuestFormatter__MESSAGE_TEMPLATE_WITHOUT_AWARDS_NAME", 
    "_RankedFinalTokenQuestFormatter__generatePointsTemplate", 
    "_RankedFinalTokenQuestFormatter__rankedController", 
    "_isQuestOfThisGroup", 
    "format", 
    "getPopUps"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter._RankedFinalTokenQuestFormatter__generatePointsTemplate

- Kind: method
- Signature: (self, points, questData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "points", 
      "questData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter", 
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

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RankedQuestAchievesFormatter__awardsStyles", 
    "_RankedQuestAchievesFormatter__getSelectableAwardCount", 
    "_RankedQuestAchievesFormatter__getYearPointsAmount", 
    "_RankedQuestAchievesFormatter__offersDP", 
    "_RankedQuestAchievesFormatter__packAward", 
    "_RankedQuestAchievesFormatter__rankAwardsFormatters", 
    "_processTokens", 
    "packAwards", 
    "packRankAwards"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__getSelectableAwardCount

- Kind: method
- Signature: (cls, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "awardsDict"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 6014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__getYearPointsAmount

- Kind: method
- Signature: (cls, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "awardsDict"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 6010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__packAward

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 6025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter.packAwards

- Kind: method
- Signature: (self, awardsDict, formattersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "awardsDict", 
      "formattersList"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter.packRankAwards

- Kind: method
- Signature: (self, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "awardsDict"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_RankedSeasonTokenQuestFormatter__R_NOTIFICATIONS", 
    "_RankedSeasonTokenQuestFormatter__eventsCache", 
    "_RankedSeasonTokenQuestFormatter__formatSeasonProgress", 
    "_RankedSeasonTokenQuestFormatter__formatTokenQuests", 
    "_RankedSeasonTokenQuestFormatter__getRankedTokens", 
    "_RankedSeasonTokenQuestFormatter__getTokensForLeague", 
    "_RankedSeasonTokenQuestFormatter__packSeasonAwards", 
    "_RankedSeasonTokenQuestFormatter__packSeasonExtra", 
    "_RankedSeasonTokenQuestFormatter__processBadges", 
    "_RankedSeasonTokenQuestFormatter__processStyles", 
    "_RankedSeasonTokenQuestFormatter__rankedController", 
    "_RankedSeasonTokenQuestFormatter__seasonAwardsFormatters", 
    "_isQuestOfThisGroup", 
    "format", 
    "getPopUps"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__formatSeasonProgress

- Kind: method
- Signature: (self, season, league, isSprinter, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "season", 
      "league", 
      "isSprinter", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__formatTokenQuests

- Kind: method
- Signature: (self, completedQuestIDs, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "completedQuestIDs", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__getRankedTokens

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__getTokensForLeague

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__packSeasonAwards

- Kind: method
- Signature: (self, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "awardsDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__packSeasonExtra

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__processBadges

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__processStyles

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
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

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_isQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RankedYearLeaderFormatter__formatFullMessage", 
    "_RankedYearLeaderFormatter__formatShortMessage", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._RankedYearLeaderFormatter__formatFullMessage

- Kind: method
- Signature: (self, yearPosition, rewardsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "yearPosition", 
      "rewardsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._RankedYearLeaderFormatter__formatShortMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter", 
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

### messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RecruitQuestsFormatter__TEMPLATE_NAME", 
    "_RecruitQuestsFormatter__eventsCache", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter", 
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

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_MESSAGE_TEMPLATE", 
    "_MESSAGE_TEMPLATE_WITH_SELECTION", 
    "_buildMessage", 
    "_isQuestOfThisGroup", 
    "_seniorityAwardCtrl", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter._buildMessage

- Kind: method
- Signature: (self, rewards, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewards", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter", 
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

### messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BASIC_FORMATER", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildMessage", 
    "_isQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter._buildMessage

- Kind: method
- Signature: (self, rewards, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewards", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "data", 
      "key", 
      "priorityLevel", 
      "messageType", 
      "messageSubtype", 
      "decorator"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ServiceChannelMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromChatAction", 
    "isHighImportance"
  ], 
  "bases": [
    "messenger.proto.bw.wrappers._ServiceChannelData"
  ]
}

### messenger.formatters.token_quest_subformatters.ServiceChannelMessage.fromChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelMessage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "chatAction", 
      "personal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/proto/bw/wrappers.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.ServiceChannelMessage.isHighImportance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelMessage"
}

### messenger.formatters.token_quest_subformatters.SkipNotificationFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_SkipNotificationFormatter__NOTIFICATION_QUEST_POSTFIX", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.SkipNotificationFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SkipNotificationFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.SkipNotificationFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SkipNotificationFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 1125, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.SteamCompletionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SteamCompletionFormatter__MESSAGE_TEMPLATE", 
    "_SteamCompletionFormatter__buildMessage", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.SteamCompletionFormatter._SteamCompletionFormatter__buildMessage

- Kind: method
- Signature: (self, rewards, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SteamCompletionFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewards", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.SteamCompletionFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SteamCompletionFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.SteamCompletionFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SteamCompletionFormatter", 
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

### messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.TOP_LEAGUE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDossierPopUps", 
    "getPopUps", 
    "getQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps

- Kind: method
- Signature: (self, dossierData, popUpRecords)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierData", 
      "popUpRecords"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup

- Kind: method
- Signature: (cls, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.UNDEFINED_LEAGUE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_WaitItemsSyncFormatter__onSyncCompleted", 
    "_WaitItemsSyncFormatter__registerHandler", 
    "_WaitItemsSyncFormatter__unregisterHandler", 
    "_itemsCache", 
    "_waitForSyncItems", 
    "isAsync"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._waitForSyncItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter", 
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

### messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase"
  ]
}

### messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 1043, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WinbackQuestAchievesFormatter__winbackController", 
    "_formatDiscounts", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getSelectableRewards"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter._formatDiscounts

- Kind: method
- Signature: (cls, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rewards"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter.getSelectableRewards

- Kind: method
- Signature: (cls, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "awardsDict"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WinbackRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter", 
    "messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase"
  ]
}

### messenger.formatters.token_quest_subformatters.WinbackRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackRewardFormatter", 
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

### messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_WinbackRewardFormatterBase__AWARD_TYPE", 
    "_WinbackRewardFormatterBase__MESSAGE_TEMPLATE", 
    "_WinbackRewardFormatterBase__SIMPLE", 
    "_WinbackRewardFormatterBase__TOKEN_TYPE", 
    "_WinbackRewardFormatterBase__buildMessage", 
    "_format", 
    "_isQuestOfThisGroup", 
    "_winbackController"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._WinbackRewardFormatterBase__buildMessage

- Kind: method
- Signature: (self, questID, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BIG_TEMPLATE", 
    "_BIG_TEMPLATE_LVL_1", 
    "_SMALL_TEMPLATE", 
    "_STEP_DAILY_ATTENDANCE", 
    "_STEP_PREFIX", 
    "_WOT_PLUS_CONST", 
    "_WotPlusAttendanceRewardsFormatter__eventsCache", 
    "_WotPlusAttendanceRewardsFormatter__getBigRewardData", 
    "_WotPlusAttendanceRewardsFormatter__getNotificationType", 
    "_WotPlusAttendanceRewardsFormatter__getSmallRewardData", 
    "_WotPlusAttendanceRewardsFormatter__lobbyContext", 
    "_WotPlusAttendanceRewardsFormatter__systemMessages", 
    "_WotPlusAttendanceRewardsFormatter__wotPlusCtrl", 
    "_collectDailyAttendanceBonuses", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getBigRewardData

- Kind: method
- Signature: (self, formattedUiRewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formattedUiRewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getNotificationType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getSmallRewardData

- Kind: method
- Signature: (self, formattedUiRewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formattedUiRewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._collectDailyAttendanceBonuses

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_collectDailyAttendanceBonuses", 
    "_isQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter"
  ]
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer._collectDailyAttendanceBonuses

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.YEAR_POINTS_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### messenger.formatters.token_quest_subformatters._logger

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

### messenger.formatters.token_quest_subformatters.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.token_quest_subformatters.first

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

### messenger.formatters.token_quest_subformatters.getBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "quest", 
      "name", 
      "value", 
      "isCompensation", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.getCustomizationItemData

- Kind: function
- Signature: (itemId, customizationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemId", 
      "customizationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.getIdxFromQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.getMergedBonusesFromDicts

- Kind: function
- Signature: (bonusesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.getRewardsForQuests

- Kind: function
- Signature: (message, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "questIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.getSourceIdFromQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.isACEmailConfirmationQuest

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.popCollectionEntitlements

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.range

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
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### messenger.formatters.token_quest_subformatters.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.token_quest_subformatters.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.range"
}

### messenger.formatters.token_quest_subformatters.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.range"
}

### messenger.formatters.token_quest_subformatters.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.token_quest_subformatters.range"
}

### messenger.formatters.token_quest_subformatters.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings._getValue (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings._readSection (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings._readUserSection (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings._setValue (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.clearCache (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.clearVersionedRules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.completeVersionedRules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.convert (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getBattleHints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getCounters (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getFavorites (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getFilter (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getFilterDefault (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getFilterDefaults (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getManualData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getNewbieHints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getNotificationDefault (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getNotifications (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getSessionSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getSettingsDefault (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getUIFlag (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.isCleanPC (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.rebindKey (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setBattleHints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setCounters (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setFavorites (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setFilter (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setManualData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setNewbieHints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setNotifications (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setSessionSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setUIFlag (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._BattleMattersAwardsFormatterBase__buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter.isWithSelectableReward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter._BattlePassAutoSelectRewardsFormatter__buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._BattlePassDefaultAwardsFormatter__buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._BattlePassDefaultAwardsFormatter__makeCollectionMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__getFormattedStyleProgress (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processLootBoxTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processRewardChoiceTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processStyleTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.CollectionsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.CollectionsFormatter._CollectionsFormatter__formatItems (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.CollectionsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.CollectionsFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.CollectionsFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.CrewPerksFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.CrewPerksFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.CrewPerksFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.CrewPerksFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.CrewPerksFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.Currency — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.Currency.convertExternal (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.Currency — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.Currency.currencyExternalName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.Currency — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.Currency.currencyInternalName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.fini (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.init (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isActive (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isFinished (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isPaused (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IBattleMattersController.showAwardView (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.IBattleMattersController.progressWatcher (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollection (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollections (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ICollectionsSystemController.cache (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.clear (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.fini (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getActionEntities (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getActions (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getActiveQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getAffectedAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getAllEvents (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getAllQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getBattleQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getBoosterAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getCompensation (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getCurrentEvents (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getDailyQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getEconomicsAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getEvents (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getFutureEvents (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getGroups (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getHiddenQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getItemAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getMotiveQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getPersonalMissions (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getPremiumQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getProgressiveReward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getQuestByID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getRankedQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getRentAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.init (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.start (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.stop (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IEventsCache.update (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.IEventsCache.dailyQuests (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.IEventsCache.isStarted (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.IEventsCache.prefetcher (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.IEventsCache.questsProgress (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.IEventsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.clear (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.getBattlesCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.getCredentials (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.getGuiCtx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.getPeripheryName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.getRegionCode (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.getServerSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.isAccountComplete (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.setAccountComplete (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.setCredentials (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.setServerSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.update (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ILobbyContext.collectUiStats (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ILobbyContext — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientShields (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCompensation (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDivision (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDivisions (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRank (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.isEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.isUnset (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearGap (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.runQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.config (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ISystemMessages — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISystemMessages.destroy (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISystemMessages — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISystemMessages.init (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISystemMessages — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISystemMessages — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ISystemMessages.pushMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ISystemMessages — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ISystemMessages.proto (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter._getDossierPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter.getQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.getQuestIdx (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.getQuestType (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.isEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.isFinished (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.isModeAvailable (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.isPromoEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.isWinbackQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWinbackController.parseOfferToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.IWinbackController.winbackConfig (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.IWinbackController.winbackPromoURL (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IWinbackController — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.IWinbackController.winbackQuests (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getExpiryTime (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getGoldReserve (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getStartTime (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getState (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getTier (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.hasSubscription (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__formatBlueprintsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBerthsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBlueprintContext (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDiscardPairModificationsMsg (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDossierString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getEntitlementsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getFinOperationString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getItemsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getL10nDescription (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getLootBoxString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getMetaUrlData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPlatformCurrenciesString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPrestigePointsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getRankedBonusBattlesString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getSlotsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankPremiumString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankmenFreeXPString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTokensString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleInfo (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleName (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__prerocessRareAchievements (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__processRentVehicleData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__waitForSyncData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._composeOperations (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatAmount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatPurchase (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getCompensationString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getCustomizationCompensationString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getMessageTemplateKey (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getOperationTimeString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getVehicleNames (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._processCompensations (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.canBeEmpty (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getBlueprintString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getCustomizationCompensationString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getEnhancementsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getEntitlementsString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getGoodiesString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getInvoiceDataAuxMessages (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getRankedBonusBattlesString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getTankmenString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getVehiclesCompensationString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getVehiclesString (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter._LootBoxTokenQuestFormatter__getInvoiceFormatMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.NotificationPriorityLevel — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RANKEDBATTLES_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedDossierKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter._RankedFinalTokenQuestFormatter__generatePointsTemplate (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter — INHERITS → messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__getSelectableAwardCount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__getYearPointsAmount (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__packAward (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter.packAwards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter.packRankAwards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__formatSeasonProgress (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__formatTokenQuests (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__getRankedTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__getTokensForLeague (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__packSeasonAwards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__packSeasonExtra (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__processBadges (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__processStyles (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter — INHERITS → messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._RankedYearLeaderFormatter__formatFullMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._RankedYearLeaderFormatter__formatShortMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter — INHERITS → messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter._buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter._buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter — INHERITS → messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.ServiceChannelMessage — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.ServiceChannelMessage.fromChatAction (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.ServiceChannelMessage — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.ServiceChannelMessage.isHighImportance (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.ServiceChannelMessage — INHERITS → messenger.proto.bw.wrappers._ServiceChannelData (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SkipNotificationFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SkipNotificationFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SkipNotificationFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SkipNotificationFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SkipNotificationFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SkipNotificationFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SteamCompletionFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SteamCompletionFormatter._SteamCompletionFormatter__buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SteamCompletionFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SteamCompletionFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SteamCompletionFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.SteamCompletionFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.SteamCompletionFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._waitForSyncItems (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter._formatDiscounts (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter.getSelectableRewards (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._WinbackRewardFormatterBase__buildMessage (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WinbackRewardFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WinbackRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer._collectDailyAttendanceBonuses (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer — INHERITS → messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getBigRewardData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getNotificationType (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getSmallRewardData (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._collectDailyAttendanceBonuses (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter.format (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters.range — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.range._newrange__getitem_slice (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.range — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.range.count (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.range — DECLARES_METHOD → messenger.formatters.token_quest_subformatters.range.index (Runtime class dictionary)
- messenger.formatters.token_quest_subformatters.range — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.range.start (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.range — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.range.step (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.range — DECLARES_PROPERTY → messenger.formatters.token_quest_subformatters.range.stop (Runtime property descriptor)
- messenger.formatters.token_quest_subformatters.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- messenger.formatters.token_quest_subformatters — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- messenger.formatters.token_quest_subformatters — IMPORTS → constants (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters — IMPORTS → gui.ranked_battles.ranked_helpers (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters — IMPORTS → logging (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters — IMPORTS → re (Runtime module namespace reference)
- messenger.formatters.token_quest_subformatters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:12Z | runtime_introspection | Read-only REPL inventory: 627 symbols and 626 relationships.
