# frontline.gui.impl.lobby.progression_screen_view runtime API

- Module: frontline.gui.impl.lobby.progression_screen_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:33Z
- Symbols: 185
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.progression_screen_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "CommonSoundSpaceSettings", 
    "EPIC_SOUND", 
    "EventBannerState", 
    "IEpicBattleMetaGameController", 
    "IGlobalListener", 
    "ProgressionScreenModel", 
    "ProgressionScreenView", 
    "R", 
    "SoundGroups", 
    "TiersSectionModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "getFrontlineState", 
    "getReceivedRewardTokens", 
    "packBonusModelAndTooltipData", 
    "setReceivedRewardTokens", 
    "showEpicRewardsSelectionWindow", 
    "showFrontlineAwards", 
    "showHangar"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.EPIC_SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.EventBannerState"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController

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

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.progression_screen_view.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IGlobalListener"
}

### frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IGlobalListener"
}

### frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IGlobalListener"
}

### frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.IGlobalListener"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getAmountRewardsToClaim", 
    "getAreRewardsJustEarned", 
    "getCountdownSeconds", 
    "getCurrentPoints", 
    "getFrontlineState", 
    "getIsMaxLevel", 
    "getLevel", 
    "getNeededPoints", 
    "getTiersSections", 
    "getTiersSectionsType", 
    "onClaimRewards", 
    "onClose", 
    "setAmountRewardsToClaim", 
    "setAreRewardsJustEarned", 
    "setCountdownSeconds", 
    "setCurrentPoints", 
    "setFrontlineState", 
    "setIsMaxLevel", 
    "setLevel", 
    "setNeededPoints", 
    "setTiersSections"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getAmountRewardsToClaim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getAreRewardsJustEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getCountdownSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getFrontlineState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getIsMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getNeededPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getTiersSections

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getTiersSectionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setAmountRewardsToClaim

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setAreRewardsJustEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setCountdownSeconds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setCurrentPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setFrontlineState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setIsMaxLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setNeededPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setTiersSections

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ProgressionScreenView__checkHasNewRewards", 
    "_ProgressionScreenView__epicController", 
    "_ProgressionScreenView__frontlineLevel", 
    "_ProgressionScreenView__frontlineProgress", 
    "_ProgressionScreenView__isMaxLevel", 
    "_ProgressionScreenView__levelUpXp", 
    "_ProgressionScreenView__newRewardsCount", 
    "_ProgressionScreenView__onClaimRewards", 
    "_ProgressionScreenView__onClose", 
    "_ProgressionScreenView__onEpicUpdated", 
    "_ProgressionScreenView__onGameModeStatusChange", 
    "_ProgressionScreenView__rewardsSelectionWindow", 
    "_ProgressionScreenView__tooltipItems", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_fillTiersSection", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateFrontlineState", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__checkHasNewRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__frontlineLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__frontlineProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__isMaxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__levelUpXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__newRewardsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onClaimRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onEpicUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onGameModeStatusChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._fillTiersSection

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._updateFrontlineState

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getEnd", 
    "getRewards", 
    "getRewardsType", 
    "getStart", 
    "setEnd", 
    "setRewards", 
    "setStart"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setEnd

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setStart

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewFlags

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

### frontline.gui.impl.lobby.progression_screen_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewFlags"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl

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

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewImpl"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings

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

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.progression_screen_view.ViewSettings"
}

### frontline.gui.impl.lobby.progression_screen_view.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.createTooltipContentDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.getFrontlineState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.getReceivedRewardTokens

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.setReceivedRewardTokens

- Kind: function
- Signature: (tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.showEpicRewardsSelectionWindow

- Kind: function
- Signature: (onRewardsReceivedCallback=, onCloseCallback=, onLoadedCallback=, isAutoDestroyWindowsOnReceivedRewards=True, level=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.showFrontlineAwards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.progression_screen_view.showHangar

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

- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._make (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.name (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.EPIC_SOUND — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.EventBannerState — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.EventBannerState._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getAmountRewardsToClaim (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getAreRewardsJustEarned (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getCountdownSeconds (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getCurrentPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getFrontlineState (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getIsMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getNeededPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getTiersSections (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.getTiersSectionsType (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setAmountRewardsToClaim (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setAreRewardsJustEarned (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setCountdownSeconds (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setCurrentPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setFrontlineState (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setIsMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setNeededPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel.setTiersSections (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__checkHasNewRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onClaimRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onClose (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onEpicUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__onGameModeStatusChange (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._fillModel (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._fillTiersSection (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._updateFrontlineState (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__frontlineLevel (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__frontlineProgress (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__isMaxLevel (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__levelUpXp (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView._ProgressionScreenView__newRewardsCount (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ProgressionScreenView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getEnd (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getRewardsType (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.getStart (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setEnd (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel.setStart (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.TiersSectionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ViewFlags — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewFlags.getViewType (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createPopOver (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings — DECLARES_METHOD → frontline.gui.impl.lobby.progression_screen_view.ViewSettings.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ViewSettings.flags (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ViewSettings.layoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ViewSettings.model (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ViewSettings.proxy (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.progression_screen_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.progression_screen_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.progression_screen_view — IMPORTS → SoundGroups (Runtime module namespace reference)
- frontline.gui.impl.lobby.progression_screen_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:48Z | runtime_introspection | Read-only REPL inventory: 185 symbols and 185 relationships.
