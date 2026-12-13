# gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:10Z
- Symbols: 363
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BattlePassCarouselDataProvider", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IRankedBattlesController", 
    "R", 
    "RankedCarouselDataProvider", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "Vehicle", 
    "absolute_import", 
    "dependency", 
    "getUnsuitable2queueTooltip"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildVehicle", 
    "_isBattlePassHidden", 
    "battlePassController"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider._isBattlePassHidden

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController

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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RankedCarouselDataProvider__rankedController", 
    "_buildVehicle", 
    "_isSuitableForQueue", 
    "_vehicleComparisonKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider._isSuitableForQueue

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 350, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.getUnsuitable2queueTooltip

- Kind: function
- Signature: (validationResult, resPath, **kwargs)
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

- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider._isBattlePassHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider._isSuitableForQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:10Z | runtime_introspection | Read-only REPL inventory: 363 symbols and 363 relationships.
