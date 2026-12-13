# frontline.gui.impl.lobby.presenters.alert_presenter runtime API

- Module: frontline.gui.impl.lobby.presenters.alert_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:31Z
- Symbols: 142
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.presenters.alert_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AlertButtonAction", 
    "AlertMessageModel", 
    "AlertPresenter", 
    "EVENT_BUS_SCOPE", 
    "FrontlineState", 
    "GUI_ITEM_TYPE", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "R", 
    "REQ_CRITERIA", 
    "ViewComponent", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "getFrontlineState", 
    "isHangarAvailable", 
    "showEpicBattlesPrimeTimeWindow"
  ]
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertButtonAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHANGE_SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getButtonLabel", 
    "getMessage", 
    "onClick", 
    "setButtonLabel", 
    "setMessage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel.getButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel.setButtonLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel.setMessage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_AlertPresenter__epicController", 
    "_AlertPresenter__itemsCache", 
    "_AlertPresenter__onClick", 
    "_AlertPresenter__onFightButtonUpdateEventHandler", 
    "_AlertPresenter__onInventoryUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "_onPrimeTimeStatusUpdated", 
    "_updateModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._AlertPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._AlertPresenter__onFightButtonUpdateEventHandler

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._AlertPresenter__onInventoryUpdate

- Kind: method
- Signature: (self, _, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._onPrimeTimeStatusUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.presenters.alert_presenter.FrontlineState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ANNOUNCE", 
    "FINISHED", 
    "FROZEN", 
    "INTRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frontline.gui.impl.lobby.presenters.alert_presenter.GUI_ITEM_TYPE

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

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController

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

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache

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

### frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA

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

### frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### frontline.gui.impl.lobby.presenters.alert_presenter.getFrontlineState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.presenters.alert_presenter.isHangarAvailable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.presenters.alert_presenter.showEpicBattlesPrimeTimeWindow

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

- frontline.gui.impl.lobby.presenters.alert_presenter.AlertButtonAction — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel.getButtonLabel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel.getMessage (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel.setButtonLabel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel.setMessage (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertMessageModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._AlertPresenter__onClick (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._AlertPresenter__onFightButtonUpdateEventHandler (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._AlertPresenter__onInventoryUpdate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._onPrimeTimeStatusUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.alert_presenter.AlertPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter.FrontlineState — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.init (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.update (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.items (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.alert_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._constructChild (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._getChild (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._getRoot (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._initChildren (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._registerChild (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._setChild (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.prepare (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.dependencies (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent.dependents (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.alert_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.alert_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- frontline.gui.impl.lobby.presenters.alert_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.impl.lobby.presenters.alert_presenter — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.alert_presenter — IMPORTS → gui.shared.events (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.alert_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:46Z | runtime_introspection | Read-only REPL inventory: 142 symbols and 142 relationships.
- 2026-12-13T12:17:31Z | runtime_introspection | Read-only REPL inventory: 142 symbols and 142 relationships.
