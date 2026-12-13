# gui.Scaleform.daapi.view.lobby.profile.seasons_manager runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.seasons_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:35Z
- Symbols: 118
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseSeasonManager", 
    "BattleTypesDropDownItems", 
    "IRankedBattlesController", 
    "ISeasonsManager", 
    "PROFILE_DROPDOWN_KEYS", 
    "R", 
    "RankedDossierKeys", 
    "_ManagersCollection", 
    "_RankedSeasonsManager", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "makeStatisticsSeasonManagers", 
    "makeTechniqueSeasonManagers", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_addSeasonToDropDown", 
    "_getLastActiveSeason", 
    "_getSeasonsProvider", 
    "_makeSeasonsDropDown", 
    "_showSeasonsDropDown", 
    "addSeasonsDropdown", 
    "getPlayersStatsBtnEnabled", 
    "getSeason", 
    "getStats", 
    "setSeason"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._addSeasonToDropDown

- Kind: method
- Signature: (itemsList, seasonID, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getLastActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getSeasonsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._makeSeasonsDropDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._showSeasonsDropDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.addSeasonsDropdown

- Kind: method
- Signature: (self, targetVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getPlayersStatsBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getStats

- Kind: method
- Signature: (self, dossierStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.setSeason

- Kind: method
- Signature: (self, seasonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleTypesDropDownItems__addEntry", 
    "addByKey", 
    "addWithKeyAndLabel"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems._BattleTypesDropDownItems__addEntry

- Kind: method
- Signature: (self, key, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addWithKeyAndLabel

- Kind: method
- Signature: (self, key, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController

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

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addSeasonsDropdown", 
    "getPlayersStatsBtnEnabled", 
    "getSeason", 
    "getStats", 
    "setSeason"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.addSeasonsDropdown

- Kind: method
- Signature: (self, targetVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getPlayersStatsBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getStats

- Kind: method
- Signature: (self, dossierStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.setSeason

- Kind: method
- Signature: (self, seasonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.PROFILE_DROPDOWN_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "CLAN", 
    "COMP7", 
    "COMPANY", 
    "EPIC_RANDOM", 
    "EQUIPMENT", 
    "FALLOUT", 
    "FORTIFICATIONS", 
    "FORTIFICATIONS_BATTLES", 
    "FORTIFICATIONS_SORTIES", 
    "HISTORICAL", 
    "RANKED", 
    "RANKED_10X10", 
    "STATICTEAM", 
    "STATICTEAM_SEASON", 
    "TEAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.RankedDossierKeys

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

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MANAGER_KEY", 
    "addSeasonsDropdown", 
    "clear", 
    "getPlayersStatsBtnEnabled", 
    "getSeason", 
    "getStats", 
    "onBattleTypeSwitched", 
    "setSeason", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.addSeasonsDropdown

- Kind: method
- Signature: (self, targetVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getPlayersStatsBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getStats

- Kind: method
- Signature: (self, dossierStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.onBattleTypeSwitched

- Kind: method
- Signature: (self, battleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.setSeason

- Kind: method
- Signature: (self, seasonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.update

- Kind: method
- Signature: (self, managersMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RankedSeasonsManager__RANKED_SEASONS_ARCHIVE", 
    "_RankedSeasonsManager__RANKED_SEASONS_ARCHIVE_10x10", 
    "_RankedSeasonsManager__hasRankedSeasonsHistory", 
    "_RankedSeasonsManager__rankedController", 
    "_addSeasonToDropDown", 
    "_getSeasonsProvider", 
    "_makeSeasonsDropDown", 
    "_showSeasonsDropDown", 
    "addSeasonsDropdown", 
    "getPlayersStatsBtnEnabled", 
    "getStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._RankedSeasonsManager__hasRankedSeasonsHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._addSeasonToDropDown

- Kind: method
- Signature: (itemsList, seasonID, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._getSeasonsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._makeSeasonsDropDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._showSeasonsDropDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.addSeasonsDropdown

- Kind: method
- Signature: (self, targetVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.getPlayersStatsBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.getStats

- Kind: method
- Signature: (self, dossierStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.makeStatisticsSeasonManagers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.makeTechniqueSeasonManagers

- Kind: function
- Signature: ()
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

- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._addSeasonToDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getLastActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getSeasonsProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._makeSeasonsDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._showSeasonsDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.addSeasonsDropdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getPlayersStatsBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.setSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager — INHERITS → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems._BattleTypesDropDownItems__addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addWithKeyAndLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.addSeasonsDropdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getPlayersStatsBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.setSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.PROFILE_DROPDOWN_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.RankedDossierKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.addSeasonsDropdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getPlayersStatsBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.onBattleTypeSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.setSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection — INHERITS → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._RankedSeasonsManager__hasRankedSeasonsHistory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._addSeasonToDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._getSeasonsProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._makeSeasonsDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._showSeasonsDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.addSeasonsDropdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.getPlayersStatsBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager — INHERITS → gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:35Z | runtime_introspection | Read-only REPL inventory: 118 symbols and 119 relationships.
