# gui.battle_results.components.ranked runtime API

- Module: gui.battle_results.components.ranked
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:33Z
- Symbols: 229
- Resources: 0

## Runtime symbols

### gui.battle_results.components.ranked

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "AccountSettings", 
    "CONST_CONTAINER", 
    "ENABLE_RANKED_ANIMATIONS", 
    "IRankedBattlesController", 
    "ISettingsCore", 
    "IconsAndShield", 
    "MiniSteps", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "RankChangesBlock", 
    "RankedChangesInfoHelper", 
    "RankedInfoHelper", 
    "RankedResultsEnableAnimation", 
    "RankedResultsInfoHelper", 
    "RankedResultsShowWidgetAnimation", 
    "RankedResultsStateBlock", 
    "RankedResultsStatusBlock", 
    "Shield", 
    "TitleAndDescription", 
    "_RCS", 
    "_getTopsLoseIcon", 
    "_getTopsNotEffectiveIcon", 
    "_getTopsTopIcon", 
    "backport", 
    "base", 
    "dependency", 
    "getBonusBattlesIncome", 
    "namedtuple", 
    "sort_keys", 
    "text_styles", 
    "typing"
  ]
}

### gui.battle_results.components.ranked.AccountSettings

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

### gui.battle_results.components.ranked.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.ranked.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

### gui.battle_results.components.ranked.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

### gui.battle_results.components.ranked.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

### gui.battle_results.components.ranked.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

### gui.battle_results.components.ranked.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

### gui.battle_results.components.ranked.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

### gui.battle_results.components.ranked.ENABLE_RANKED_ANIMATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.ranked.IRankedBattlesController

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

### gui.battle_results.components.ranked.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

### gui.battle_results.components.ranked.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### gui.battle_results.components.ranked.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.IconsAndShield

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

IconsAndShield(icon, shield)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "icon", 
    "shield"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.components.ranked.IconsAndShield._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IconsAndShield"
}

### gui.battle_results.components.ranked.IconsAndShield._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new IconsAndShield object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IconsAndShield"
}

### gui.battle_results.components.ranked.IconsAndShield._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new IconsAndShield object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.IconsAndShield"
}

### gui.battle_results.components.ranked.IconsAndShield.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.IconsAndShield"
}

### gui.battle_results.components.ranked.IconsAndShield.shield

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.IconsAndShield"
}

### gui.battle_results.components.ranked.MiniSteps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STEPS_EARNED", 
    "STEPS_EARNED_BONUS", 
    "STEP_EARNED", 
    "STEP_EARNED_BONUS", 
    "STEP_LOST", 
    "STEP_NOT_CHANGED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_results.components.ranked.RANKEDBATTLES_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 210, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.ranked.RankChangesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "description", 
    "descriptionIcon", 
    "icon", 
    "linkage", 
    "plateIcon", 
    "setRecord", 
    "shieldCount", 
    "shieldIcon", 
    "state", 
    "title"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.ranked.RankChangesBlock.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

### gui.battle_results.components.ranked.RankChangesBlock.descriptionIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

### gui.battle_results.components.ranked.RankChangesBlock.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

### gui.battle_results.components.ranked.RankChangesBlock.linkage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

### gui.battle_results.components.ranked.RankChangesBlock.plateIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

### gui.battle_results.components.ranked.RankChangesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

### gui.battle_results.components.ranked.RankChangesBlock.shieldCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

### gui.battle_results.components.ranked.RankChangesBlock.shieldIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

### gui.battle_results.components.ranked.RankChangesBlock.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

### gui.battle_results.components.ranked.RankChangesBlock.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

### gui.battle_results.components.ranked.RankedChangesInfoHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_MINI_STEPS_ICONS", 
    "_RankedChangesInfoHelper__getRankIcon", 
    "_STATE_TO_SUBTASK", 
    "_STEPS_ICONS", 
    "_TITLE_LABEL_MAP", 
    "_getDescriptionIcon", 
    "_getLoserBounds", 
    "_getPlayerPosition", 
    "_getWinnerBounds", 
    "makeIcons", 
    "makeSubTaskState", 
    "makeTitleAndDescription", 
    "settingsCore"
  ], 
  "bases": [
    "gui.battle_results.components.ranked.RankedInfoHelper"
  ]
}

### gui.battle_results.components.ranked.RankedChangesInfoHelper._RankedChangesInfoHelper__getRankIcon

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

### gui.battle_results.components.ranked.RankedChangesInfoHelper._getDescriptionIcon

- Kind: method
- Signature: (self, state, stepChanges, updatedStepChanges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

### gui.battle_results.components.ranked.RankedChangesInfoHelper._getLoserBounds

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

### gui.battle_results.components.ranked.RankedChangesInfoHelper._getPlayerPosition

- Kind: method
- Signature: (self, allyVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

### gui.battle_results.components.ranked.RankedChangesInfoHelper._getWinnerBounds

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

### gui.battle_results.components.ranked.RankedChangesInfoHelper.makeIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

### gui.battle_results.components.ranked.RankedChangesInfoHelper.makeSubTaskState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

### gui.battle_results.components.ranked.RankedChangesInfoHelper.makeTitleAndDescription

- Kind: method
- Signature: (self, allyVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

### gui.battle_results.components.ranked.RankedInfoHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RESOURCE_MAP", 
    "_reusable", 
    "getRankChangeStatus", 
    "rankedController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.ranked.RankedInfoHelper.getRankChangeStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedInfoHelper"
}

### gui.battle_results.components.ranked.RankedResultsEnableAnimation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.ranked.RankedResultsEnableAnimation._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsEnableAnimation"
}

### gui.battle_results.components.ranked.RankedResultsInfoHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CHANGE_TO_ALIAS_STATE", 
    "_RankedResultsInfoHelper__getNextStandoff", 
    "_RankedResultsInfoHelper__getStepInfo", 
    "_RankedResultsInfoHelper__getStepTypeByDiff", 
    "_STATUS_LABEL_MAP", 
    "getListsData", 
    "getPlayerStandoff", 
    "getPlayersNumber", 
    "getStandoff", 
    "makeState", 
    "makeStatusLabel"
  ], 
  "bases": [
    "gui.battle_results.components.ranked.RankedInfoHelper"
  ]
}

### gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getNextStandoff

- Kind: method
- Signature: (cls, standoff, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

### gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getStepInfo

- Kind: method
- Signature: (cls, stepElement, rankChanges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

### gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getStepTypeByDiff

- Kind: method
- Signature: (cls, stepDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

### gui.battle_results.components.ranked.RankedResultsInfoHelper.getListsData

- Kind: method
- Signature: (self, isLoser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

### gui.battle_results.components.ranked.RankedResultsInfoHelper.getPlayerStandoff

- Kind: method
- Signature: (self, team, position, stepChanges, updatedStepChanges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

### gui.battle_results.components.ranked.RankedResultsInfoHelper.getPlayersNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

### gui.battle_results.components.ranked.RankedResultsInfoHelper.getStandoff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

### gui.battle_results.components.ranked.RankedResultsInfoHelper.makeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

### gui.battle_results.components.ranked.RankedResultsInfoHelper.makeStatusLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

### gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_convert", 
    "rankedController"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation"
}

### gui.battle_results.components.ranked.RankedResultsStateBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.ranked.RankedResultsStateBlock._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsStateBlock"
}

### gui.battle_results.components.ranked.RankedResultsStatusBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.ranked.RankedResultsStatusBlock._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsStatusBlock"
}

### gui.battle_results.components.ranked.Shield

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Shield(shieldCount, shieldIcon, plateIcon)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "plateIcon", 
    "shieldCount", 
    "shieldIcon"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.components.ranked.Shield._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

### gui.battle_results.components.ranked.Shield._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Shield object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

### gui.battle_results.components.ranked.Shield._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Shield object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

### gui.battle_results.components.ranked.Shield.plateIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

### gui.battle_results.components.ranked.Shield.shieldCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

### gui.battle_results.components.ranked.Shield.shieldIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

### gui.battle_results.components.ranked.TitleAndDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TitleAndDescription(title, description, descriptionIcon)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "description", 
    "descriptionIcon", 
    "title"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.components.ranked.TitleAndDescription._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

### gui.battle_results.components.ranked.TitleAndDescription._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TitleAndDescription object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

### gui.battle_results.components.ranked.TitleAndDescription._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TitleAndDescription object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

### gui.battle_results.components.ranked.TitleAndDescription.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

### gui.battle_results.components.ranked.TitleAndDescription.descriptionIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

### gui.battle_results.components.ranked.TitleAndDescription.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

### gui.battle_results.components.ranked._RCS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BONUS_STEPS_EARNED", 
    "BONUS_STEP_EARNED", 
    "DIVISION_EARNED", 
    "LEAGUE_EARNED", 
    "NOTHING_CHANGED", 
    "QUAL_EARNED", 
    "QUAL_UNBURN_EARNED", 
    "RANK_EARNED", 
    "RANK_LOST", 
    "RANK_SHIELD_PROTECTED", 
    "RANK_UNBURN_PROTECTED", 
    "STEPS_EARNED", 
    "STEP_EARNED", 
    "STEP_LOST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_results.components.ranked._getTopsLoseIcon

- Kind: function
- Signature: (topNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.ranked._getTopsNotEffectiveIcon

- Kind: function
- Signature: (topNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.ranked._getTopsTopIcon

- Kind: function
- Signature: (topNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.ranked.getBonusBattlesIncome

- Kind: function
- Signature: (resRoot, stepsCount, efficiencyCount, isStepsDaily)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.ranked.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings._getValue (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings._readSection (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings._readUserSection (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings._setValue (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.clearCache (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.convert (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getCounters (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getFavorites (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getFilter (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getManualData (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getNotifications (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.rebindKey (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setCounters (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setFavorites (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setFilter (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setManualData (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setNotifications (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — DECLARES_METHOD → gui.battle_results.components.ranked.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.ranked.CONST_CONTAINER — DECLARES_METHOD → gui.battle_results.components.ranked.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER — DECLARES_METHOD → gui.battle_results.components.ranked.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER — DECLARES_METHOD → gui.battle_results.components.ranked.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER — DECLARES_METHOD → gui.battle_results.components.ranked.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER — DECLARES_METHOD → gui.battle_results.components.ranked.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER — DECLARES_METHOD → gui.battle_results.components.ranked.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — DECLARES_METHOD → gui.battle_results.components.ranked.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.components.ranked.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.init (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.ranked.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_PROPERTY → gui.battle_results.components.ranked.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_PROPERTY → gui.battle_results.components.ranked.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_PROPERTY → gui.battle_results.components.ranked.ISettingsCore.options (Runtime property descriptor)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_PROPERTY → gui.battle_results.components.ranked.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_results.components.ranked.ISettingsCore — DECLARES_PROPERTY → gui.battle_results.components.ranked.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_results.components.ranked.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.ranked.IconsAndShield — DECLARES_METHOD → gui.battle_results.components.ranked.IconsAndShield._asdict (Runtime class dictionary)
- gui.battle_results.components.ranked.IconsAndShield — DECLARES_METHOD → gui.battle_results.components.ranked.IconsAndShield._make (Runtime class dictionary)
- gui.battle_results.components.ranked.IconsAndShield — DECLARES_METHOD → gui.battle_results.components.ranked.IconsAndShield._replace (Runtime class dictionary)
- gui.battle_results.components.ranked.IconsAndShield — DECLARES_PROPERTY → gui.battle_results.components.ranked.IconsAndShield.icon (Runtime property descriptor)
- gui.battle_results.components.ranked.IconsAndShield — DECLARES_PROPERTY → gui.battle_results.components.ranked.IconsAndShield.shield (Runtime property descriptor)
- gui.battle_results.components.ranked.IconsAndShield — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.ranked.MiniSteps — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.components.ranked.RANKEDBATTLES_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.ranked.RankChangesBlock — DECLARES_METHOD → gui.battle_results.components.ranked.RankChangesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.ranked.RankChangesBlock — DECLARES_PROPERTY → gui.battle_results.components.ranked.RankChangesBlock.description (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock — DECLARES_PROPERTY → gui.battle_results.components.ranked.RankChangesBlock.descriptionIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock — DECLARES_PROPERTY → gui.battle_results.components.ranked.RankChangesBlock.icon (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock — DECLARES_PROPERTY → gui.battle_results.components.ranked.RankChangesBlock.linkage (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock — DECLARES_PROPERTY → gui.battle_results.components.ranked.RankChangesBlock.plateIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock — DECLARES_PROPERTY → gui.battle_results.components.ranked.RankChangesBlock.shieldCount (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock — DECLARES_PROPERTY → gui.battle_results.components.ranked.RankChangesBlock.shieldIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock — DECLARES_PROPERTY → gui.battle_results.components.ranked.RankChangesBlock.state (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock — DECLARES_PROPERTY → gui.battle_results.components.ranked.RankChangesBlock.title (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedChangesInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedChangesInfoHelper._RankedChangesInfoHelper__getRankIcon (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedChangesInfoHelper._getDescriptionIcon (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedChangesInfoHelper._getLoserBounds (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedChangesInfoHelper._getPlayerPosition (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedChangesInfoHelper._getWinnerBounds (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedChangesInfoHelper.makeIcons (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedChangesInfoHelper.makeSubTaskState (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedChangesInfoHelper.makeTitleAndDescription (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper — INHERITS → gui.battle_results.components.ranked.RankedInfoHelper (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedInfoHelper.getRankChangeStatus (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedInfoHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsEnableAnimation — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsEnableAnimation._convert (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsEnableAnimation — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getNextStandoff (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getStepInfo (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getStepTypeByDiff (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsInfoHelper.getListsData (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsInfoHelper.getPlayerStandoff (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsInfoHelper.getPlayersNumber (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsInfoHelper.getStandoff (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsInfoHelper.makeState (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsInfoHelper.makeStatusLabel (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper — INHERITS → gui.battle_results.components.ranked.RankedInfoHelper (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation._convert (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsStateBlock — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsStateBlock._convert (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsStateBlock — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsStatusBlock — DECLARES_METHOD → gui.battle_results.components.ranked.RankedResultsStatusBlock._convert (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsStatusBlock — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.ranked.Shield — DECLARES_METHOD → gui.battle_results.components.ranked.Shield._asdict (Runtime class dictionary)
- gui.battle_results.components.ranked.Shield — DECLARES_METHOD → gui.battle_results.components.ranked.Shield._make (Runtime class dictionary)
- gui.battle_results.components.ranked.Shield — DECLARES_METHOD → gui.battle_results.components.ranked.Shield._replace (Runtime class dictionary)
- gui.battle_results.components.ranked.Shield — DECLARES_PROPERTY → gui.battle_results.components.ranked.Shield.plateIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.Shield — DECLARES_PROPERTY → gui.battle_results.components.ranked.Shield.shieldCount (Runtime property descriptor)
- gui.battle_results.components.ranked.Shield — DECLARES_PROPERTY → gui.battle_results.components.ranked.Shield.shieldIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.Shield — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.ranked.TitleAndDescription — DECLARES_METHOD → gui.battle_results.components.ranked.TitleAndDescription._asdict (Runtime class dictionary)
- gui.battle_results.components.ranked.TitleAndDescription — DECLARES_METHOD → gui.battle_results.components.ranked.TitleAndDescription._make (Runtime class dictionary)
- gui.battle_results.components.ranked.TitleAndDescription — DECLARES_METHOD → gui.battle_results.components.ranked.TitleAndDescription._replace (Runtime class dictionary)
- gui.battle_results.components.ranked.TitleAndDescription — DECLARES_PROPERTY → gui.battle_results.components.ranked.TitleAndDescription.description (Runtime property descriptor)
- gui.battle_results.components.ranked.TitleAndDescription — DECLARES_PROPERTY → gui.battle_results.components.ranked.TitleAndDescription.descriptionIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.TitleAndDescription — DECLARES_PROPERTY → gui.battle_results.components.ranked.TitleAndDescription.title (Runtime property descriptor)
- gui.battle_results.components.ranked.TitleAndDescription — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.ranked._RCS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.components.ranked — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.ranked — IMPORTS → gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- gui.battle_results.components.ranked — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.ranked — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_results.components.ranked — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.ranked — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:40Z | runtime_introspection | Read-only REPL inventory: 229 symbols and 229 relationships.
