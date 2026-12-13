# gui.game_control.RentalsController runtime API

- Module: gui.game_control.RentalsController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:08Z
- Symbols: 176
- Resources: 0

## Runtime symbols

### gui.game_control.RentalsController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "IRentalsController", 
    "IS_RENTALS_ENABLED", 
    "ISeasonsController", 
    "Money", 
    "RENT_TYPE_WEIGHTS", 
    "REQ_CRITERIA", 
    "RentType", 
    "RentalsController", 
    "SEASON_NAME_BY_TYPE", 
    "SeasonRentDuration", 
    "absolute_import", 
    "calculateSeasonRentPrice", 
    "copy", 
    "dependency", 
    "itemgetter", 
    "maxsize", 
    "time_utils", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.game_control.RentalsController.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController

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

### gui.game_control.RentalsController.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IEpicBattleMetaGameController"
}

### gui.game_control.RentalsController.IItemsCache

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

### gui.game_control.RentalsController.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.IItemsCache"
}

### gui.game_control.RentalsController.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IItemsCache"
}

### gui.game_control.RentalsController.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IItemsCache"
}

### gui.game_control.RentalsController.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.IItemsCache"
}

### gui.game_control.RentalsController.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IItemsCache"
}

### gui.game_control.RentalsController.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IItemsCache"
}

### gui.game_control.RentalsController.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.IItemsCache"
}

### gui.game_control.RentalsController.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.RentalsController.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IRentalsController"
}

### gui.game_control.RentalsController.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IRentalsController"
}

### gui.game_control.RentalsController.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.IRentalsController"
}

### gui.game_control.RentalsController.IS_RENTALS_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.RentalsController.ISeasonsController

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

### gui.game_control.RentalsController.ISeasonsController.getCurrentCycleID

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.ISeasonsController"
}

### gui.game_control.RentalsController.ISeasonsController.getCurrentSeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.ISeasonsController"
}

### gui.game_control.RentalsController.ISeasonsController.getSeason

- Kind: method
- Signature: (self, seasonType, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.ISeasonsController"
}

### gui.game_control.RentalsController.ISeasonsController.hasAnySeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.ISeasonsController"
}

### gui.game_control.RentalsController.ISeasonsController.isSeasonActive

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.ISeasonsController"
}

### gui.game_control.RentalsController.ISeasonsController.isSeasonCycleActive

- Kind: method
- Signature: (self, cycleID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.ISeasonsController"
}

### gui.game_control.RentalsController.ISeasonsController.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.ISeasonsController"
}

### gui.game_control.RentalsController.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.RentalsController.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.Money"
}

### gui.game_control.RentalsController.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.RentalsController.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.REQ_CRITERIA"
}

### gui.game_control.RentalsController.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.REQ_CRITERIA"
}

### gui.game_control.RentalsController.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.REQ_CRITERIA"
}

### gui.game_control.RentalsController.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.REQ_CRITERIA"
}

### gui.game_control.RentalsController.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.REQ_CRITERIA"
}

### gui.game_control.RentalsController.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.REQ_CRITERIA"
}

### gui.game_control.RentalsController.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.REQ_CRITERIA"
}

### gui.game_control.RentalsController.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.RentalsController.RentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_RentalsController__clearRentTimeNotifyCallback", 
    "_RentalsController__cycleFilter", 
    "_RentalsController__filterSeasonCyclePackages", 
    "_RentalsController__notifyRentTime", 
    "_RentalsController__onSyncCompleted", 
    "_RentalsController__seasonFilter", 
    "_RentalsController__startRentTimeNotifyCallback", 
    "_stop", 
    "_update", 
    "epicController", 
    "filterRentPackages", 
    "fini", 
    "getDeltaPeriod", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "isEnabled", 
    "itemsCache", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "seasonsController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IRentalsController"
  ]
}

### gui.game_control.RentalsController.RentalsController._RentalsController__clearRentTimeNotifyCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController._RentalsController__cycleFilter

- Kind: method
- Signature: (self, cycleID, seasonType, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController._RentalsController__filterSeasonCyclePackages

- Kind: method
- Signature: (packagesToFilter, filterFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController._RentalsController__notifyRentTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController._RentalsController__onSyncCompleted

- Kind: method
- Signature: (self, _, invalidItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController._RentalsController__seasonFilter

- Kind: method
- Signature: (self, seasonID, seasonType, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController._RentalsController__startRentTimeNotifyCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController._update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController.getDeltaPeriod

- Kind: method
- Signature: (delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.RentalsController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.RentalsController.RentalsController"
}

### gui.game_control.RentalsController.SeasonRentDuration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTIRE_SEASON", 
    "SEASON_CYCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.RentalsController.calculateSeasonRentPrice

- Kind: function
- Signature: (priceForLastCycle, priceForSeason, currentCycleIdx, numCycles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.RentalsController.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.RentalsController.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.RentalsController.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.game_control.RentalsController.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.RentalsController.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.game_control.RentalsController.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.RentalsController.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.RentalsController.IItemsCache — DECLARES_METHOD → gui.game_control.RentalsController.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.RentalsController.IItemsCache — DECLARES_METHOD → gui.game_control.RentalsController.IItemsCache.init (Runtime class dictionary)
- gui.game_control.RentalsController.IItemsCache — DECLARES_METHOD → gui.game_control.RentalsController.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.RentalsController.IItemsCache — DECLARES_METHOD → gui.game_control.RentalsController.IItemsCache.update (Runtime class dictionary)
- gui.game_control.RentalsController.IItemsCache — DECLARES_PROPERTY → gui.game_control.RentalsController.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.RentalsController.IItemsCache — DECLARES_PROPERTY → gui.game_control.RentalsController.IItemsCache.items (Runtime property descriptor)
- gui.game_control.RentalsController.IItemsCache — DECLARES_PROPERTY → gui.game_control.RentalsController.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.RentalsController.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.RentalsController.IRentalsController — DECLARES_METHOD → gui.game_control.RentalsController.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.game_control.RentalsController.IRentalsController — DECLARES_METHOD → gui.game_control.RentalsController.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.game_control.RentalsController.IRentalsController — DECLARES_METHOD → gui.game_control.RentalsController.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.game_control.RentalsController.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.RentalsController.ISeasonsController — DECLARES_METHOD → gui.game_control.RentalsController.ISeasonsController.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.RentalsController.ISeasonsController — DECLARES_METHOD → gui.game_control.RentalsController.ISeasonsController.getCurrentSeason (Runtime class dictionary)
- gui.game_control.RentalsController.ISeasonsController — DECLARES_METHOD → gui.game_control.RentalsController.ISeasonsController.getSeason (Runtime class dictionary)
- gui.game_control.RentalsController.ISeasonsController — DECLARES_METHOD → gui.game_control.RentalsController.ISeasonsController.hasAnySeason (Runtime class dictionary)
- gui.game_control.RentalsController.ISeasonsController — DECLARES_METHOD → gui.game_control.RentalsController.ISeasonsController.isSeasonActive (Runtime class dictionary)
- gui.game_control.RentalsController.ISeasonsController — DECLARES_METHOD → gui.game_control.RentalsController.ISeasonsController.isSeasonCycleActive (Runtime class dictionary)
- gui.game_control.RentalsController.ISeasonsController — DECLARES_METHOD → gui.game_control.RentalsController.ISeasonsController.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.RentalsController.ISeasonsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money._Money__convert (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money._copy (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money._setValue (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.apply (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.copy (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.exchange (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.extractMoneyDict (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.get (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.getCurrency (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.getNegative (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.getPositive (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.getSetCurrencies (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.getShortage (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.getSignValue (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.hasMoney (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.isCompound (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.isCurrencyDefined (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.isDefined (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.isSet (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.items (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.iterallitems (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.iteritems (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.makeFrom (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.makeMoney (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.replace (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.replaceAll (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.toAbs (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.toDict (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.toDictsList (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.toMoneyTuple (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.toNonNegative (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_METHOD → gui.game_control.RentalsController.Money.toSignDict (Runtime class dictionary)
- gui.game_control.RentalsController.Money — DECLARES_PROPERTY → gui.game_control.RentalsController.Money.bpcoin (Runtime property descriptor)
- gui.game_control.RentalsController.Money — DECLARES_PROPERTY → gui.game_control.RentalsController.Money.credits (Runtime property descriptor)
- gui.game_control.RentalsController.Money — DECLARES_PROPERTY → gui.game_control.RentalsController.Money.crystal (Runtime property descriptor)
- gui.game_control.RentalsController.Money — DECLARES_PROPERTY → gui.game_control.RentalsController.Money.currencies (Runtime property descriptor)
- gui.game_control.RentalsController.Money — DECLARES_PROPERTY → gui.game_control.RentalsController.Money.equipCoin (Runtime property descriptor)
- gui.game_control.RentalsController.Money — DECLARES_PROPERTY → gui.game_control.RentalsController.Money.eventCoin (Runtime property descriptor)
- gui.game_control.RentalsController.Money — DECLARES_PROPERTY → gui.game_control.RentalsController.Money.gold (Runtime property descriptor)
- gui.game_control.RentalsController.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.RentalsController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.RentalsController.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.RentalsController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.RentalsController.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.RentalsController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.RentalsController.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.RentalsController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.RentalsController.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.RentalsController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.RentalsController.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.RentalsController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.RentalsController.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.RentalsController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.RentalsController.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.RentalsController.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.RentalsController.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController._RentalsController__clearRentTimeNotifyCallback (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController._RentalsController__cycleFilter (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController._RentalsController__filterSeasonCyclePackages (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController._RentalsController__notifyRentTime (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController._RentalsController__onSyncCompleted (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController._RentalsController__seasonFilter (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController._RentalsController__startRentTimeNotifyCallback (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController._stop (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController._update (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController.filterRentPackages (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController.fini (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController.getDeltaPeriod (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController.isEnabled (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController.onDisconnected (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — DECLARES_METHOD → gui.game_control.RentalsController.RentalsController.onLobbyInited (Runtime class dictionary)
- gui.game_control.RentalsController.RentalsController — INHERITS → skeletons.gui.game_control.IRentalsController (Runtime class __bases__)
- gui.game_control.RentalsController.SeasonRentDuration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.RentalsController.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.RentalsController — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.RentalsController — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.RentalsController — IMPORTS → copy (Runtime module namespace reference)
- gui.game_control.RentalsController — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.RentalsController — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.RentalsController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:52Z | runtime_introspection | Read-only REPL inventory: 176 symbols and 178 relationships.
