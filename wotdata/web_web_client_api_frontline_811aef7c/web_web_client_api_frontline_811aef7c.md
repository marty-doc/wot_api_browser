# web.web_client_api.frontline runtime API

- Module: web.web_client_api.frontline
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:13Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### web.web_client_api.frontline

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FrontLineWebApi", 
    "IEpicBattleMetaGameController", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.frontline.FrontLineWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FrontLineWebApi__epicController", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "getHandlers", 
    "handleGetCalendarInfo", 
    "handleGetPlayerDiscount", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.frontline.FrontLineWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.FrontLineWebApi"
}

### web.web_client_api.frontline.FrontLineWebApi.handleGetCalendarInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.FrontLineWebApi"
}

### web.web_client_api.frontline.FrontLineWebApi.handleGetPlayerDiscount

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.FrontLineWebApi"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController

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

### web.web_client_api.frontline.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

### web.web_client_api.frontline.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.frontline.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.frontline.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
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

- web.web_client_api.frontline.FrontLineWebApi — DECLARES_METHOD → web.web_client_api.frontline.FrontLineWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.frontline.FrontLineWebApi — DECLARES_METHOD → web.web_client_api.frontline.FrontLineWebApi.handleGetCalendarInfo (Runtime class dictionary)
- web.web_client_api.frontline.FrontLineWebApi — DECLARES_METHOD → web.web_client_api.frontline.FrontLineWebApi.handleGetPlayerDiscount (Runtime class dictionary)
- web.web_client_api.frontline.FrontLineWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_METHOD → web.web_client_api.frontline.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController — DECLARES_PROPERTY → web.web_client_api.frontline.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- web.web_client_api.frontline.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.frontline.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- web.web_client_api.frontline.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.frontline — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:13Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 85 relationships.
