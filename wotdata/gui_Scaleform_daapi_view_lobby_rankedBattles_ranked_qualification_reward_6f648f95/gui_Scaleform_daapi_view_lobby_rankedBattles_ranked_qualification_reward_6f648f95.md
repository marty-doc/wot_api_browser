# gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards runtime API

- Module: gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:41Z
- Symbols: 161
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "IRankedBattlesController", 
    "InjectComponentAdaptor", 
    "OrderedDict", 
    "R", 
    "RankedQualificationRewards", 
    "RankedQualificationRewardsBattleBonusModel", 
    "RankedQualificationRewardsView", 
    "RankedQualificationRewardsViewModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ZERO_RANK_ID", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "first", 
    "packBonusModelAndTooltipData"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getBattlesCount", 
    "getBonuses", 
    "getBonusesType", 
    "setBattlesCount", 
    "setBonuses"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.setBattlesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_RankedQualificationRewardsView__currentBattles", 
    "_RankedQualificationRewardsView__quests", 
    "_RankedQualificationRewardsView__rankedController", 
    "_RankedQualificationRewardsView__tooltipItems", 
    "_RankedQualificationRewardsView__totalBattles", 
    "_RankedQualificationRewardsView__update", 
    "_RankedQualificationRewardsView__updateData", 
    "_RankedQualificationRewardsView__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getBattleBonuses", 
    "getBattleBonusesType", 
    "getCurrentProgress", 
    "getTotalProgress", 
    "setBattleBonuses", 
    "setCurrentProgress", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getBattleBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getBattleBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setBattleBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setTotalProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ZERO_RANK_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.packBonusModelAndTooltipData

- Kind: function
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

- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.fromkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.iterkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.itervalues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.keys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.move_to_end (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.pop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.popitem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.setdefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.values (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBonusesType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.setBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.setBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getBattleBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getBattleBonusesType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getTotalProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setBattleBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setTotalProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__updateViewModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createPopOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.flags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.layoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.model (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:41Z | runtime_introspection | Read-only REPL inventory: 161 symbols and 161 relationships.
