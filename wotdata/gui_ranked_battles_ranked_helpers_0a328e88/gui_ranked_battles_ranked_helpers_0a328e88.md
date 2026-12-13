# gui.ranked_battles.ranked_helpers runtime API

- Module: gui.ranked_battles.ranked_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:09Z
- Symbols: 144
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ILobbyContext", 
    "IRankedBattlesController", 
    "LOBBY_SUB_LANDING_PARAM", 
    "QUALIFICATION_QUEST", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "RANKED_QUEST_ID_PREFIX", 
    "RankedTokenQuestPostfix", 
    "SEASON_RATING_PARAM", 
    "_AlertMessage", 
    "_logger", 
    "backport", 
    "dependency", 
    "getBonusBattlesIncome", 
    "getBonusBattlesLabel", 
    "getBonusMultiplierLabel", 
    "getDataFromFinalTokenQuestID", 
    "getDataFromSeasonTokenQuestID", 
    "getQualificationBattlesCountFromID", 
    "getRankedBattlesInfoPageUrl", 
    "getRankedBattlesIntroPageUrl", 
    "getRankedBattlesSeasonGapUrl", 
    "getRankedBattlesSeasonRatingUrl", 
    "getRankedBattlesShopUrl", 
    "getRankedBattlesYearRatingUrl", 
    "getShieldSizeByRankSize", 
    "isFinalTokenQuest", 
    "isLeaderTokenQuest", 
    "isQualificationQuestID", 
    "isRankedQuestID", 
    "isSeasonTokenQuest", 
    "logging", 
    "makeStatTooltip", 
    "makeTooltip", 
    "namedtuple", 
    "sound_manager", 
    "stats_composer", 
    "text_styles", 
    "typing", 
    "web_season_provider", 
    "year_position_provider"
  ]
}

### gui.ranked_battles.ranked_helpers.ILobbyContext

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

### gui.ranked_battles.ranked_helpers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController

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

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

### gui.ranked_battles.ranked_helpers.LOBBY_SUB_LANDING_PARAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.ranked_helpers.QUALIFICATION_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.ranked_helpers.RANKEDBATTLES_ALIASES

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

### gui.ranked_battles.ranked_helpers.RANKED_QUEST_ID_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.ranked_helpers.RankedTokenQuestPostfix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMON", 
    "FINAL", 
    "LEADER", 
    "SPRINTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.ranked_helpers.SEASON_RATING_PARAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.ranked_helpers._AlertMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_AlertMessage(alertType, alertStr, buttonVisible)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alertStr", 
    "alertType", 
    "buttonVisible"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.ranked_battles.ranked_helpers._AlertMessage._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

### gui.ranked_battles.ranked_helpers._AlertMessage._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AlertMessage object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

### gui.ranked_battles.ranked_helpers._AlertMessage._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AlertMessage object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

### gui.ranked_battles.ranked_helpers._AlertMessage.alertStr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

### gui.ranked_battles.ranked_helpers._AlertMessage.alertType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

### gui.ranked_battles.ranked_helpers._AlertMessage.buttonVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

### gui.ranked_battles.ranked_helpers._logger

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

### gui.ranked_battles.ranked_helpers.getBonusBattlesIncome

- Kind: function
- Signature: (resRoot, stepsCount, efficiencyCount, isStepsDaily)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getBonusBattlesLabel

- Kind: function
- Signature: (bonusBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getBonusMultiplierLabel

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getDataFromFinalTokenQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getDataFromSeasonTokenQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getQualificationBattlesCountFromID

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getRankedBattlesInfoPageUrl

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getRankedBattlesIntroPageUrl

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getRankedBattlesSeasonGapUrl

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getRankedBattlesSeasonRatingUrl

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getRankedBattlesShopUrl

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getRankedBattlesYearRatingUrl

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.getShieldSizeByRankSize

- Kind: function
- Signature: (rankSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.isFinalTokenQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.isLeaderTokenQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.isQualificationQuestID

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.isRankedQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.isSeasonTokenQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.makeStatTooltip

- Kind: function
- Signature: (statKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_helpers.namedtuple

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

- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.ILobbyContext — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.RANKEDBATTLES_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.RankedTokenQuestPostfix — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers._AlertMessage — DECLARES_METHOD → gui.ranked_battles.ranked_helpers._AlertMessage._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers._AlertMessage — DECLARES_METHOD → gui.ranked_battles.ranked_helpers._AlertMessage._make (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers._AlertMessage — DECLARES_METHOD → gui.ranked_battles.ranked_helpers._AlertMessage._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers._AlertMessage — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers._AlertMessage.alertStr (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers._AlertMessage — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers._AlertMessage.alertType (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers._AlertMessage — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers._AlertMessage.buttonVisible (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers._AlertMessage — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.ranked_battles.ranked_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers — IMPORTS → gui.ranked_battles.ranked_helpers.sound_manager (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers — IMPORTS → gui.ranked_battles.ranked_helpers.stats_composer (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers — IMPORTS → gui.ranked_battles.ranked_helpers.web_season_provider (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers — IMPORTS → gui.ranked_battles.ranked_helpers.year_position_provider (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers — IMPORTS → logging (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:09Z | runtime_introspection | Read-only REPL inventory: 144 symbols and 128 relationships.
