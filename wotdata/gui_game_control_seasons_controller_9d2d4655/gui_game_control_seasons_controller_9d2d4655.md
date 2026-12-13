# gui.game_control.seasons_controller runtime API

- Module: gui.game_control.seasons_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:10Z
- Symbols: 201
- Resources: 0

## Runtime symbols

### gui.game_control.seasons_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "GameSeasonType", 
    "IEpicBattleMetaGameController", 
    "IEventBattlesController", 
    "IMapboxController", 
    "IRankedBattlesController", 
    "ISeasonsController", 
    "SeasonsController", 
    "SoftException", 
    "absolute_import", 
    "collectSeasonProviderHandler", 
    "dependency", 
    "registerSeasonProviderHandler"
  ]
}

### gui.game_control.seasons_controller.GameSeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "EPIC", 
    "EVENT_BATTLES", 
    "GRINCH", 
    "MAPBOX", 
    "NONE", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

### gui.game_control.seasons_controller.IEventBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.seasons_controller.IEventBattlesController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEventBattlesController"
}

### gui.game_control.seasons_controller.IEventBattlesController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEventBattlesController"
}

### gui.game_control.seasons_controller.IEventBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEventBattlesController"
}

### gui.game_control.seasons_controller.IEventBattlesController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IEventBattlesController"
}

### gui.game_control.seasons_controller.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.seasons_controller.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

### gui.game_control.seasons_controller.IRankedBattlesController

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

### gui.game_control.seasons_controller.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

### gui.game_control.seasons_controller.ISeasonsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getCurrentCycleID", 
    "getCurrentSeason", 
    "getSeason", 
    "hasAnySeason", 
    "isSeasonActive", 
    "isSeasonCycleActive", 
    "isWithinSeasonTime", 
    "onSeasonChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.seasons_controller.ISeasonsController.getCurrentCycleID

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

### gui.game_control.seasons_controller.ISeasonsController.getCurrentSeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

### gui.game_control.seasons_controller.ISeasonsController.getSeason

- Kind: method
- Signature: (self, seasonType, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

### gui.game_control.seasons_controller.ISeasonsController.hasAnySeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

### gui.game_control.seasons_controller.ISeasonsController.isSeasonActive

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

### gui.game_control.seasons_controller.ISeasonsController.isSeasonCycleActive

- Kind: method
- Signature: (self, cycleID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

### gui.game_control.seasons_controller.ISeasonsController.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

### gui.game_control.seasons_controller.SeasonsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SeasonsController__getSeasonProviderChecked", 
    "getCurrentCycleID", 
    "getCurrentSeason", 
    "getSeason", 
    "hasAnySeason", 
    "isSeasonActive", 
    "isSeasonCycleActive", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonsController"
  ]
}

### gui.game_control.seasons_controller.SeasonsController._SeasonsController__getSeasonProviderChecked

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

### gui.game_control.seasons_controller.SeasonsController.getCurrentCycleID

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

### gui.game_control.seasons_controller.SeasonsController.getCurrentSeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

### gui.game_control.seasons_controller.SeasonsController.getSeason

- Kind: method
- Signature: (self, seasonType, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

### gui.game_control.seasons_controller.SeasonsController.hasAnySeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

### gui.game_control.seasons_controller.SeasonsController.isSeasonActive

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

### gui.game_control.seasons_controller.SeasonsController.isSeasonCycleActive

- Kind: method
- Signature: (self, cycleID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

### gui.game_control.seasons_controller.SeasonsController.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

### gui.game_control.seasons_controller.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.game_control.seasons_controller.collectSeasonProviderHandler

- Kind: function
- Signature: (seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.seasons_controller.registerSeasonProviderHandler

- Kind: function
- Signature: (seasonType, seasonControllerHandler)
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

- gui.game_control.seasons_controller.GameSeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.seasons_controller.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.game_control.seasons_controller.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.seasons_controller.IEventBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.game_control.seasons_controller.IEventBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.game_control.seasons_controller.IEventBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IEventBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.game_control.seasons_controller.IEventBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seasons_controller.IEventBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.isActive (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.isEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_METHOD → gui.game_control.seasons_controller.IMapboxController.showSurvey (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController — DECLARES_PROPERTY → gui.game_control.seasons_controller.IMapboxController.surveyManager (Runtime property descriptor)
- gui.game_control.seasons_controller.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seasons_controller.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — DECLARES_METHOD → gui.game_control.seasons_controller.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seasons_controller.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.seasons_controller.ISeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.ISeasonsController.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.ISeasonsController.getCurrentSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.ISeasonsController.getSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.ISeasonsController.hasAnySeason (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.ISeasonsController.isSeasonActive (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.ISeasonsController.isSeasonCycleActive (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.ISeasonsController.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seasons_controller.SeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.SeasonsController._SeasonsController__getSeasonProviderChecked (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.SeasonsController.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.SeasonsController.getCurrentSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.SeasonsController.getSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.SeasonsController.hasAnySeason (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.SeasonsController.isSeasonActive (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.SeasonsController.isSeasonCycleActive (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController — DECLARES_METHOD → gui.game_control.seasons_controller.SeasonsController.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController — INHERITS → skeletons.gui.game_control.ISeasonsController (Runtime class __bases__)
- gui.game_control.seasons_controller.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.game_control.seasons_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:53Z | runtime_introspection | Read-only REPL inventory: 201 symbols and 203 relationships.
