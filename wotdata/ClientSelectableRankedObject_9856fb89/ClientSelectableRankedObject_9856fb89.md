# ClientSelectableRankedObject runtime API

- Module: ClientSelectableRankedObject
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:24Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### ClientSelectableRankedObject

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ClientSelectableObject", 
    "ClientSelectableRankedObject", 
    "IRankedBattlesController", 
    "absolute_import", 
    "dependency"
  ]
}

### ClientSelectableRankedObject.ClientSelectableObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_addEdgeDetect", 
    "_delEdgeDetect", 
    "_getCollisionModelsPrereqs", 
    "_getModelHeight", 
    "enabled", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "prerequisites", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "hangar_selectable_objects.interfaces.ISelectableObject"
  ]
}

### ClientSelectableRankedObject.ClientSelectableObject._addEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject._delEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject._getCollisionModelsPrereqs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject._getModelHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject.onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject.onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject.setEnable

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableObject.setHighlight

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableObject"
}

### ClientSelectableRankedObject.ClientSelectableRankedObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ClientSelectableRankedObject__onGameModeStatusUpdate", 
    "_ClientSelectableRankedObject__rankedController", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### ClientSelectableRankedObject.ClientSelectableRankedObject._ClientSelectableRankedObject__onGameModeStatusUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableRankedObject"
}

### ClientSelectableRankedObject.ClientSelectableRankedObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableRankedObject"
}

### ClientSelectableRankedObject.ClientSelectableRankedObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableRankedObject"
}

### ClientSelectableRankedObject.ClientSelectableRankedObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.ClientSelectableRankedObject"
}

### ClientSelectableRankedObject.IRankedBattlesController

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

### ClientSelectableRankedObject.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

### ClientSelectableRankedObject.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableRankedObject.IRankedBattlesController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject._addEdgeDetect (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject._delEdgeDetect (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject._getCollisionModelsPrereqs (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject._getModelHeight (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject.onMouseClick (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject.onMouseDown (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject.onMouseUp (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject.prerequisites (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject.setEnable (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableObject.setHighlight (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableObject — DECLARES_PROPERTY → ClientSelectableRankedObject.ClientSelectableObject.enabled (Runtime property descriptor)
- ClientSelectableRankedObject.ClientSelectableObject — INHERITS → BigWorld.Entity (Runtime class __bases__)
- ClientSelectableRankedObject.ClientSelectableObject — INHERITS → hangar_selectable_objects.interfaces.ISelectableObject (Runtime class __bases__)
- ClientSelectableRankedObject.ClientSelectableRankedObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableRankedObject._ClientSelectableRankedObject__onGameModeStatusUpdate (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableRankedObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableRankedObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableRankedObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableRankedObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableRankedObject — DECLARES_METHOD → ClientSelectableRankedObject.ClientSelectableRankedObject.onMouseClick (Runtime class dictionary)
- ClientSelectableRankedObject.ClientSelectableRankedObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getClientRank (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getClientShields (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getCompensation (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getDivision (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getDivisions (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getRank (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.isEnabled (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.isUnset (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.isYearGap (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.runQuests (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — DECLARES_METHOD → ClientSelectableRankedObject.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- ClientSelectableRankedObject.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- ClientSelectableRankedObject.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- ClientSelectableRankedObject — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:35Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 96 relationships.
