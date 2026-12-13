# frontline.gui.impl.lobby.tank_setup.interactor runtime API

- Module: frontline.gui.impl.lobby.tank_setup.interactor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:49Z
- Symbols: 138
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.tank_setup.interactor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ActionsFactory", 
    "AsyncReturn", 
    "BaseAutoRenewal", 
    "BaseEquipmentInteractor", 
    "BaseSetupModel", 
    "FrontlineConst", 
    "FrontlineInteractor", 
    "IEpicBattleMetaGameController", 
    "ReservesAutoRenewal", 
    "absolute_import", 
    "adisp_process", 
    "await_callback", 
    "becomeNonPlayerState", 
    "dependency", 
    "showFrontlineConfirmDialog", 
    "wg_async", 
    "wg_await"
  ]
}

### frontline.gui.impl.lobby.tank_setup.interactor.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_value", 
    "_vehicle", 
    "changeValue", 
    "getLocalValue", 
    "getValue", 
    "processVehicleAutoRenewal", 
    "setLocalValue", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.changeValue

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getLocalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.setLocalValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_installedIndices", 
    "_playerLayout", 
    "_resetInstalledIndices", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "buyMore", 
    "changeSlotItem", 
    "getPlayerLayout", 
    "revertSlot", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor._resetInstalledIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor._resetPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.changeSlotItem

- Kind: method
- Signature: (self, slotID, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.getPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.revertSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_ABILITIES", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_FrontlineInteractor__epicController", 
    "_checkboxState", 
    "_createAutoRenewal", 
    "applyAutoRenewal", 
    "applyQuit", 
    "confirm", 
    "getChangedList", 
    "getCheckboxState", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getPendingPurchaseSkillIds", 
    "getSetupLayout", 
    "revert", 
    "setCheckboxState", 
    "showExitConfirmDialog", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
  ]
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.applyAutoRenewal

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getChangedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getCheckboxState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getPendingPurchaseSkillIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.setCheckboxState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController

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

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getValue", 
    "processVehicleAutoRenewal"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
  ]
}

### frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal"
}

### frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal"
}

### frontline.gui.impl.lobby.tank_setup.interactor.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.tank_setup.interactor.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.tank_setup.interactor.becomeNonPlayerState

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.tank_setup.interactor.showFrontlineConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.tank_setup.interactor.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.tank_setup.interactor.wg_await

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

- frontline.gui.impl.lobby.tank_setup.interactor.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.changeValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor._resetInstalledIndices (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor._resetPlayerLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.buyMore (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.changeSlotItem (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.getPlayerLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.revertSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.setItem (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.showExitConfirmDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.swapSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — DECLARES_PROPERTY → frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor.affectsTTC (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseEquipmentInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getFilterType (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSlotsType (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.getTabsType (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.setSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.dealPanel (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.filter (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel.tabs (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.interactor.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineConst — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor._createAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.applyAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.applyQuit (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.confirm (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getChangedList (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getCheckboxState (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getCurrentLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getInstalledLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getName (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getPendingPurchaseSkillIds (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.getSetupLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.revert (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.setCheckboxState (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.showExitConfirmDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor.updateFrom (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.FrontlineInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal.getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.interactor.ReservesAutoRenewal — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.interactor — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- frontline.gui.impl.lobby.tank_setup.interactor — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:49Z | runtime_introspection | Read-only REPL inventory: 138 symbols and 134 relationships.
