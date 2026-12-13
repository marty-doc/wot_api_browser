# frontline.gui.prb_control.entities.epic.pre_queue.permissions runtime API

- Module: frontline.gui.prb_control.entities.epic.pre_queue.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:35Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### frontline.gui.prb_control.entities.epic.pre_queue.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EpicPermissions", 
    "IEpicBattleMetaGameController", 
    "PreQueuePermissions", 
    "absolute_import", 
    "dependency", 
    "time_utils"
  ]
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.EpicPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EpicPermissions__epicCtrl", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.EpicPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.EpicPermissions"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController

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

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.PreQueuePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.PreQueuePermissions"
}

### frontline.gui.prb_control.entities.epic.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.permissions.PreQueuePermissions"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.prb_control.entities.epic.pre_queue.permissions.EpicPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.EpicPermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.EpicPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.pre_queue.permissions — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:50Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 86 relationships.
