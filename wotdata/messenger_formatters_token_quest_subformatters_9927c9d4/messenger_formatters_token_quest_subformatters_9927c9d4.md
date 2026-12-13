# messenger.formatters.token_quest_subformatters runtime API

- Module: messenger.formatters.token_quest_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:07Z
- Symbols: 627
- Resources: 0

## Runtime symbols

### messenger.formatters.token_quest_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 95, 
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
  "attribute_count": 17, 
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
  "attribute_count": 66, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.AccountSettings"
}

### messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 4, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatter"
}

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase"
}

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase"
}

### messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersAwardsFormatterBase"
}

### messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersClientAwardsFormatter"
}

### messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter.isWithSelectableReward

- Kind: method
- Signature: (cls, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattleMattersQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassAutoSelectRewardsFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._BattlePassDefaultAwardsFormatter__makeCollectionMessage

- Kind: method
- Signature: (self, entitlements, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassDefaultAwardsFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processLootBoxTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processRewardChoiceTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._BattlePassQuestAchievesFormatter__processStyleTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.BattlePassQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.CollectionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.CollectionsFormatter"
}

### messenger.formatters.token_quest_subformatters.CollectionsFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.CollectionsFormatter"
}

### messenger.formatters.token_quest_subformatters.CrewPerksFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.CrewPerksFormatter"
}

### messenger.formatters.token_quest_subformatters.CrewPerksFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.CrewPerksFormatter"
}

### messenger.formatters.token_quest_subformatters.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.Currency"
}

### messenger.formatters.token_quest_subformatters.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.Currency"
}

### messenger.formatters.token_quest_subformatters.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.Currency"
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
  "attribute_count": 43, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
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
  "owner_class": "messenger.formatters.token_quest_subformatters.IBattleMattersController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ICollectionsSystemController"
}

### messenger.formatters.token_quest_subformatters.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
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
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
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
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
}

### messenger.formatters.token_quest_subformatters.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IEventsCache"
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
  "attribute_count": 38, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ILobbyContext"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IRankedBattlesController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
}

### messenger.formatters.token_quest_subformatters.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISeniorityAwardsController"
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
  "attribute_count": 9, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages"
}

### messenger.formatters.token_quest_subformatters.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages"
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages"
}

### messenger.formatters.token_quest_subformatters.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ISystemMessages"
}

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
}

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
}

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
}

### messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter.getQuestOfThisGroup

- Kind: method
- Signature: (cls, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
}

### messenger.formatters.token_quest_subformatters.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
}

### messenger.formatters.token_quest_subformatters.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWinbackController"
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
  "attribute_count": 47, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.IWotPlusController"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBerthsString

- Kind: method
- Signature: (cls, berths)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBlueprintContext

- Kind: method
- Signature: (cls, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDiscardPairModificationsMsg

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDossierString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getEntitlementsString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getFinOperationString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getItemsString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getL10nDescription

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getLootBoxString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getMetaUrlData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPlatformCurrenciesString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPrestigePointsString

- Kind: method
- Signature: (cls, prestigePoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getRankedBonusBattlesString

- Kind: method
- Signature: (self, persistentBattles, dailyBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getSlotsString

- Kind: method
- Signature: (cls, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankPremiumString

- Kind: method
- Signature: (cls, expireTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankmenFreeXPString

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTokensString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleInfo

- Kind: method
- Signature: (cls, vehData, isWithdrawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleName

- Kind: method
- Signature: (cls, vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__prerocessRareAchievements

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__processRentVehicleData

- Kind: method
- Signature: (rentData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._InvoiceReceivedFormatter__waitForSyncData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._composeOperations

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatAmount

- Kind: method
- Signature: (self, assetType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatData

- Kind: method
- Signature: (self, assetType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._formatPurchase

- Kind: method
- Signature: (self, assetType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getCompensationString

- Kind: method
- Signature: (cls, compensationMoney, strItemNames, htmlTplPostfix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getCustomizationCompensationString

- Kind: method
- Signature: (cls, compensationMoney, strItemType, strItemName, amount, htmlTplPostfix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getMessageTemplateKey

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getOperationTimeString

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._getVehicleNames

- Kind: method
- Signature: (cls, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter._processCompensations

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getBlueprintString

- Kind: method
- Signature: (cls, blueprints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getCustomizationCompensationString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getEnhancementsString

- Kind: method
- Signature: (cls, enhancements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getEntitlementsString

- Kind: method
- Signature: (entitlements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getGoodiesString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getInvoiceDataAuxMessages

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getRankedBonusBattlesString

- Kind: method
- Signature: (persistentBattles, dailyBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getTankmenString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getVehiclesCompensationString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter.getVehiclesString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.InvoiceReceivedFormatter"
}

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.LootBoxTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData"
}

### messenger.formatters.token_quest_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData"
}

### messenger.formatters.token_quest_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.MessageData"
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
  "attribute_count": 10, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.NotificationPriorityLevel"
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.RANKEDBATTLES_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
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
  "attribute_count": 4, 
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
  "attribute_count": 11, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedFinalTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__getYearPointsAmount

- Kind: method
- Signature: (cls, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._RankedQuestAchievesFormatter__packAward

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter.packAwards

- Kind: method
- Signature: (self, awardsDict, formattersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter.packRankAwards

- Kind: method
- Signature: (self, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__formatTokenQuests

- Kind: method
- Signature: (self, completedQuestIDs, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__getRankedTokens

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__getTokensForLeague

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__packSeasonAwards

- Kind: method
- Signature: (self, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__packSeasonExtra

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__processBadges

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._RankedSeasonTokenQuestFormatter__processStyles

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedSeasonTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedTokenQuestFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._RankedYearLeaderFormatter__formatShortMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter"
}

### messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RankedYearLeaderFormatter"
}

### messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter"
}

### messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.RecruitQuestsFormatter"
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter"
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter"
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsFormatter"
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter"
}

### messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SeniorityAwardsVehicleSelectedFormatter"
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

### messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

### messenger.formatters.token_quest_subformatters.ServiceChannelMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.ServiceChannelMessage"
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
  "attribute_count": 5, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.SkipNotificationFormatter"
}

### messenger.formatters.token_quest_subformatters.SkipNotificationFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SkipNotificationFormatter"
}

### messenger.formatters.token_quest_subformatters.SteamCompletionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.SteamCompletionFormatter"
}

### messenger.formatters.token_quest_subformatters.SteamCompletionFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SteamCompletionFormatter"
}

### messenger.formatters.token_quest_subformatters.SteamCompletionFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.SteamCompletionFormatter"
}

### messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 17, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TimeFormatter"
}

### messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

### messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

### messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup

- Kind: method
- Signature: (cls, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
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
  "attribute_count": 9, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter"
}

### messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter"
}

### messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter"
}

### messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter._waitForSyncItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter"
}

### messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WaitItemsSyncFormatter"
}

### messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackClientRewardFormatter"
}

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter.getSelectableRewards

- Kind: method
- Signature: (cls, awardsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackQuestAchievesFormatter"
}

### messenger.formatters.token_quest_subformatters.WinbackRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackRewardFormatter"
}

### messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase"
}

### messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase"
}

### messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WinbackRewardFormatterBase"
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter"
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getNotificationType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter"
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._WotPlusAttendanceRewardsFormatter__getSmallRewardData

- Kind: method
- Signature: (self, formattedUiRewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter"
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._collectDailyAttendanceBonuses

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter"
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter"
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatter"
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer"
}

### messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.WotPlusAttendanceRewardsFormatterTestSMViewer"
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
  "callable": true
}

### messenger.formatters.token_quest_subformatters.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "attribute_count": 6, 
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
  "callable": true
}

### messenger.formatters.token_quest_subformatters.getBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.token_quest_subformatters.getCustomizationItemData

- Kind: function
- Signature: (itemId, customizationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.token_quest_subformatters.getIdxFromQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.token_quest_subformatters.getMergedBonusesFromDicts

- Kind: function
- Signature: (bonusesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.token_quest_subformatters.getRewardsForQuests

- Kind: function
- Signature: (message, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.token_quest_subformatters.getSourceIdFromQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.token_quest_subformatters.isACEmailConfirmationQuest

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.token_quest_subformatters.popCollectionEntitlements

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.token_quest_subformatters.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "owner_class": "messenger.formatters.token_quest_subformatters.range"
}

### messenger.formatters.token_quest_subformatters.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.range"
}

### messenger.formatters.token_quest_subformatters.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.token_quest_subformatters.range"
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
  "callable": true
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

- 2026-12-13T12:34:07Z | runtime_introspection | Read-only REPL inventory: 627 symbols and 626 relationships.
