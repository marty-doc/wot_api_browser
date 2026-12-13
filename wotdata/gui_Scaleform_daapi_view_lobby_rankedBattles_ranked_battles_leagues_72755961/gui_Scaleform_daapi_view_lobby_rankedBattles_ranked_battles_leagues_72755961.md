# gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues runtime API

- Module: gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:39Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IItemsCache", 
    "IRankedBattlesController", 
    "IResetablePage", 
    "RankedBattlesLeaguesView", 
    "RankedBattlesLeaguesViewMeta", 
    "UNDEFINED_LEAGUE_ID", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "leagues_vos", 
    "ranked_helpers"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IResetablePage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IResetablePage.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IResetablePage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_RankedBattlesLeaguesView__dossierUpdateCallBack", 
    "_RankedBattlesLeaguesView__onRankedUpdate", 
    "_RankedBattlesLeaguesView__onWebSeasonInfoUpdate", 
    "_RankedBattlesLeaguesView__setBonusBattlesCount", 
    "_RankedBattlesLeaguesView__setEfficiencyData", 
    "_RankedBattlesLeaguesView__setEmptyLeagueAndPositionData", 
    "_RankedBattlesLeaguesView__setLeagueAndPositionData", 
    "_RankedBattlesLeaguesView__setStatsData", 
    "_dispose", 
    "_populate", 
    "itemsCache", 
    "rankedController", 
    "reset"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RankedBattlesLeaguesViewMeta.RankedBattlesLeaguesViewMeta", 
    "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_page.IResetablePage"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__dossierUpdateCallBack

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__onRankedUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__onWebSeasonInfoUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__setBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__setEfficiencyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__setEmptyLeagueAndPositionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__setLeagueAndPositionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__setStatsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setBonusBattlesLabelS", 
    "as_setDataS", 
    "as_setEfficiencyDataS", 
    "as_setRatingDataS", 
    "as_setStatsDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta.as_setBonusBattlesLabelS

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta.as_setEfficiencyDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta.as_setRatingDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta.as_setStatsDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.UNDEFINED_LEAGUE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IResetablePage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IResetablePage.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.IResetablePage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta.as_setBonusBattlesLabelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta.as_setEfficiencyDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta.as_setRatingDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta.as_setStatsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__dossierUpdateCallBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__onRankedUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__onWebSeasonInfoUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__setBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__setEfficiencyData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__setEmptyLeagueAndPositionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__setLeagueAndPositionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._RankedBattlesLeaguesView__setStatsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — INHERITS → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_page.IResetablePage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues.RankedBattlesLeaguesView — INHERITS → gui.Scaleform.daapi.view.meta.RankedBattlesLeaguesViewMeta.RankedBattlesLeaguesViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues — IMPORTS → gui.ranked_battles.ranked_builders.leagues_vos (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues — IMPORTS → gui.ranked_battles.ranked_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_leagues — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:39Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 108 relationships.
